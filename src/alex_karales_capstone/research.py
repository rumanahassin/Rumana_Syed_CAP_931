"""Bounded public-web research. Search snippets are discovery hints, never evidence."""
import ipaddress
import socket
import re
from urllib.parse import urlsplit, urljoin
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import requests
from bs4 import BeautifulSoup
from ddgs import DDGS


def public_url(url):
    p = urlsplit(url)
    if p.scheme not in ('https','http') or not p.hostname or p.username or p.password or p.port not in (None,80,443) or any(c.isspace() for c in url):
        raise ValueError('Only public HTTP(S) URLs are allowed')
    if not all(ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(p.hostname, p.port or (443 if p.scheme=='https' else 80), type=socket.SOCK_STREAM)):
        raise ValueError('Non-public network destination rejected')
    return url


def fetch(url, keywords):
    with requests.Session() as session:
        session.trust_env = False
        for _ in range(4):
            public_url(url)
            with session.get(url, timeout=(5,12), stream=True, allow_redirects=False, headers={'User-Agent':'NovaSales educational research/1.0'}) as r:
                if r.is_redirect:
                    url = urljoin(url,r.headers['Location']); continue
                r.raise_for_status()
                if 'html' not in r.headers.get('Content-Type','').lower():
                    raise ValueError('Only HTML web pages supported')
                data=bytearray()
                for chunk in r.iter_content(16384):
                    data.extend(chunk)
                    if len(data)>3_000_000: raise ValueError('Page too large')
                soup=BeautifulSoup(bytes(data),'html.parser')
                title=soup.title.get_text(' ',strip=True) if soup.title else urlsplit(url).hostname
                for tag in soup(['script','style','nav','footer','header','noscript']): tag.decompose()
                paragraphs=list(dict.fromkeys(t.get_text(' ',strip=True) for t in soup.find_all(['p','h1','h2','h3','li']) if len(t.get_text(' ',strip=True))>=45))
                words=set(re.findall(r'[a-z0-9]{4,}',keywords.lower()))
                ranked=sorted(enumerate(paragraphs),key=lambda x:(-len(words & set(re.findall(r'[a-z0-9]{4,}',x[1].lower()))),x[0]))
                text='\n'.join(p for _,p in ranked[:18])[:6500]
                if len(text)<120: raise ValueError('Insufficient extracted content')
                return {'url':url,'title':title[:200],'text':text,'retrieved_at':datetime.now(timezone.utc).isoformat()}
        raise ValueError('Redirect limit exceeded')


def search(query):
    return DDGS(timeout=12).text(query,max_results=3)


def research(inputs, extra_urls=()):
    host=urlsplit(inputs.company_url).hostname
    category=inputs.product_category
    queries=[('strategy',f'site:{host.removeprefix("www.")} {category} strategy security press release'),('financial',f'site:{host.removeprefix("www.")} annual report {category}'),('leadership',f'site:{host.removeprefix("www.")} {inputs.target_customer} leadership security'),('jobs',f'{host} careers {category} job posting')]
    queries += [('competitor',f'{host} {urlsplit(u).hostname} partnership {category}') for u in inputs.competitors[:4]]
    errors=[]; candidates=[('company',inputs.company_url)]+[('competitor',u) for u in inputs.competitors[:4]]+[('provided',u) for u in extra_urls[:6]]
    def lookup(item):
        role,q=item
        try: return role,search(q),None
        except Exception as e: return role,[],type(e).__name__
    with ThreadPoolExecutor(max_workers=4) as pool:
        for role,results,error in pool.map(lookup,queries):
            if error: errors.append(f'{role} search: {error}')
            candidates.extend((role,r['href']) for r in results[:2] if r.get('href'))
    unique=list(dict.fromkeys(u for _,u in candidates))[:24]
    roles={u:role for role,u in reversed(candidates)}
    def retrieve(u):
        try: return fetch(u,category+' '+inputs.target_customer+' security identity governance annual report '+ ' '.join(inputs.competitors)),None
        except Exception as e: return None,f'{urlsplit(u).hostname}: {type(e).__name__}'
    sources=[]
    with ThreadPoolExecutor(max_workers=6) as pool:
        for u,(source,error) in zip(unique,pool.map(retrieve,unique)):
            if error: errors.append(error)
            else:
                source.update(id=f'S{len(sources)+1}',role=roles[u]); sources.append(source)
    return {'sources':sources,'errors':errors,'queries':[q for _,q in queries],'company_id':host}
