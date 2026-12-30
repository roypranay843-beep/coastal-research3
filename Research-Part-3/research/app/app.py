import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from pathlib import Path
from engine import load,score
root=Path(__file__).parent
st.set_page_config(page_title='Coastal monitor',layout='wide')
st.title('Coastal chlorophyll-a monitor')
st.caption('Northern Bay of Bengal  /  Satellite anomaly screening  /  Research prototype')
mode=st.radio('View',['2023 replay','Score new observations','Seasonal comparison'],horizontal=True)
if mode=='2023 replay':
    components.html((root/'Coastal_Monitor.html').read_text(encoding='utf8'),height=1040,scrolling=True)
elif mode=='Seasonal comparison':
    st.image(str(root/'season.png'))
    st.image(str(root/'monthly.png'))
    st.caption('2023 grid-day coverage during monsoon was 18.09%. Missing observations remain unclassified.')
else:
    st.write('Upload a CSV of 22 engineered features in original units. Each row represents one grid-day. Model scores use the frozen 2018–2022 CatBoost fit.')
    st.download_button('Download synthetic example',(root/'example.csv').read_bytes(),'example.csv','text/csv')
    st.markdown('**Green** · routine monitoring &nbsp; **Yellow** · increased monitoring &nbsp; **Red** · priority investigation')
    demo=st.checkbox('Score the synthetic example')
    file=root/'example.csv' if demo else st.file_uploader('Feature CSV',type='csv')
    if file is not None:
        try:
            model=st.cache_resource(load)()
            r=score(model,pd.read_csv(file))
        except Exception as exc:
            st.error(str(exc))
            st.stop()
        if demo:st.info('Synthetic demonstration only')
        for col,k in zip(st.columns(3),['Green','Yellow','Red']):
            col.metric(k,int((r.Warning==k).sum()))
        st.dataframe(r)
        st.download_button('Download scores',r.to_csv(index=False).encode(),'scores.csv','text/csv')
    st.caption('No automated satellite feed or validated lead time. Scores do not establish water safety.')
