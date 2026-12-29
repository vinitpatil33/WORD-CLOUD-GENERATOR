# Creative WordCloud Generator

Turn pasted text or a Wikipedia article into a word cloud with Python and Streamlit. Frequent words appear larger, making it easy to spot recurring terms in survey responses, speeches, or notes.

## Run locally

With Python and Git installed, run these commands in a terminal.

```bash
git clone https://github.com/vinitpatil33/WORD-CLOUD-GENERATOR.git
cd WORD-CLOUD-GENERATOR
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit if your browser does not open automatically.

## Create your first word cloud

1. Choose **Text** and paste your text, or select **Topic (Wikipedia)** and enter an article title. Wikipedia lookup requires internet access.
2. Optionally upload a PNG or JPG mask to shape the cloud.
3. Choose the background color, contour color, color map, and maximum number of words.
4. Select **Generate WordCloud**, then **Download WordCloud** to save `wordcloud.png`.
