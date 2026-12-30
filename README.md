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

## Shape masks

Use a dark silhouette on a white or transparent background. Words fill the non-white area. A solid black circle on a transparent PNG produces a round cloud. Keep images within 12 megapixels. The app scales the longest side down to 1,600 pixels when needed. If words do not fit, try a wider silhouette.

## Run with Docker

```sh
docker build -t word-cloud .
docker run --rm -p 127.0.0.1:8501:8501 word-cloud
```

Open http://localhost:8501. Run `python -m unittest` in a local Python environment with the dependencies installed to check generation and mask handling.
