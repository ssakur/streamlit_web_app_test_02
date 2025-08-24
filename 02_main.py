import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
import time


st.title('Streamlit 超入門')

st.write('プログレスバーの表示')
'Start!!'

latest_iteration = st.empty()
bar = st.progress(0)

for i in range(100):
    latest_iteration.text(f'Iteration {i+1}')
    bar.progress(i + 1)
    time.sleep(0.1)

'Done!!!'

left_column, right_column = st.columns(2)

button = left_column.button('右カラムの文字を追加')
if button:
    right_column.write('ここは右カラム')

expander1 = st.expander('問い合わせ1')
expander1.write('問い合わせ1の回答')
expander2 = st.expander('問い合わせ2')
expander2.write('問い合わせ2の回答')

# df = pd.DataFrame(
#     np.random.rand(100, 2)/[50, 50] + [35.69, 139.70],
#     columns=['lat', 'lon']
# )

# # st.table(df.style.highlight_max(axis=0))
# st.map(df)

# st.write('Display Image')

# option = st.selectbox(
#     '好きな数字を教えてください',
#     list(range(1, 11))
# )
# text = st.text_input('あなたの趣味を教えてください。')
# 'あなたの趣味は、', text, 'です。'

condition = st.slider('あなたの今の調子は？', 0, 100, 50)
'あなたの調子は', condition, 'です。'

# if st.checkbox('Show Image'):
#     img = Image.open('./icon_squirrel.png')
#     st.image(img, caption='Squirrel')

# """
# # 章
# ## 節
# ### 項

# ```python
# import streamlit as st
# import numpy as np
# import pandas as pd
# ```
# """

