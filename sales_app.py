import json
import streamlit as st
from alex_karales_capstone.refinement import run_v3
from alex_karales_capstone.intelligence import pdf_report, extract_upload, example
from alex_karales_capstone.models import SalesInputs
from alex_karales_capstone.research import research
st.set_page_config(page_title='NovaSales Intelligence',layout='wide')
st.title('NovaSales Intelligence')
st.caption('Public-source sales research | CAP 931 | Rumana Syed')
e=example()
with st.form('sales'):
    product=st.text_input('Product name',e.product_name)
    company=st.text_input('Prospect URL',e.company_url)
    category=st.text_input('Product category or description',e.product_category)
    competitors=st.text_area('Competitor URLs (one per line)','\n'.join(e.competitors))
    value=st.text_area('Value proposition',e.value_proposition)
    target=st.text_input('Target customer name',e.target_customer)
    extra=st.text_area('Additional public evidence URLs (optional)')
    upload=st.file_uploader('Optional product overview (text sent to model)',type=['pdf','docx','pptx','txt'])
    name=st.selectbox('Model',['openai/gpt-oss-20b','openai/gpt-oss-120b'])
    submit=st.form_submit_button('Generate sales intelligence')
if submit:
    try:
        inputs=SalesInputs.from_form(product,company,category,competitors,value,target)
        doc=extract_upload(upload.name,upload.getvalue()) if upload else ''
        with st.spinner('Retrieving sources and running specialized agents...'):
            evidence=research(inputs,extra.splitlines()); result=run_v3(inputs,evidence,name,doc)
            st.session_state['report']=(result,inputs)
    except Exception as exc: st.error('Unable to complete: '+type(exc).__name__)
if 'report' in st.session_state:
    r,i=st.session_state['report']; st.subheader('Findings requiring human review')
    for row in r['findings']: st.write(row['agent'],row['kind'],row['claim'],row['source_id'])
    st.write('Retrieval warnings',r['gaps']); st.dataframe(r['sources']); st.dataframe([{k:v for k,v in x.items() if k!='raw'} for x in r['runs']]); st.download_button('Download evidence and agent results',json.dumps(r,indent=2),'sales_report.json')
    try: st.download_button('Download one-page PDF',pdf_report(r,i),'sales_brief.pdf','application/pdf')
    except ValueError as exc: st.warning(str(exc))
