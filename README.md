# 🎥 YouTube Video Summarizer

An AI-powered YouTube video summarizer built with **Python**, **Streamlit**, and **Google Gemini**. Paste a YouTube video URL and instantly get concise summaries in multiple formats.

## ✨ Features

* 📄 Summarize any YouTube video with transcripts enabled.
* 📝 Multiple summary styles:

  * Bullet Points
  * Time Stamped
  * Detailed Notes
  * Study Notes
  * ELI5
  * Blog Post
* 🧩 Automatic chunking for long videos.
* ⚡ Streamlit caching for faster repeated summaries.
* 📥 Download summaries as Markdown files.
* 🚨 Proper error handling for missing or disabled transcripts.

---

## 🛠 Tech Stack

* **Python**
* **Streamlit**
* **Google Gemini API**
* **youtube-transcript-api**
* **python-dotenv**

---

## 📂 Project Structure

```text
yt_summarizer/
│
├── ui.py                 # Streamlit interface
├── summarizer.py         # Core summarization logic
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── TO_BE_IMPLEMENTED.md
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/<your-username>/yt_summarizer.git
cd yt_summarizer
```

### Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Get a Gemini API key from Google AI Studio.

---

## ▶ Running the App

```bash
streamlit run ui.py
```

Then open:

```text
http://localhost:8501
```

---

## 🎯 Supported Summary Styles

| Style          | Description                        |
| -------------- | ---------------------------------- |
| Bullet Points  | Quick overview                     |
| Time Stamped   | Topic-wise summary with timestamps |
| Detailed Notes | Detailed explanation               |
| Study Notes    | Revision-friendly notes            |
| ELI5           | Simplified explanation             |
| Blog Post      | Blog/article format                |

---

## 📸 Example

### Input

```text
https://www.youtube.com/watch?v=xxxxxxxx
```

### Output

```markdown
# Summary

## Introduction
- Topic overview

## Main Concepts
- Key point 1
- Key point 2

## Conclusion
- Final takeaway
```

---

## Current Limitations

* Videos must have transcripts available.
* Videos with disabled transcripts are unsupported.
* Playlist summarization is not implemented yet.
* Only Markdown export is currently supported.

---

## Future Features

* [ ] Playlist summarization
* [ ] Chapter-wise summaries
* [ ] PDF and DOCX export
* [ ] Flashcard generation
* [ ] Quiz generation
* [ ] Learning roadmap
* [ ] Code snippet extraction
* [ ] Key takeaways
* [ ] Semantic search using embeddings
* [ ] Chat with videos (RAG)
* [ ] Timestamp search
* [ ] Video metadata display
* [ ] Video and audio download using yt-dlp

See `TO_BE_IMPLEMENTED.md` for the complete roadmap.

---

## Dependencies

```text
streamlit
google-genai
youtube-transcript-api
python-dotenv
```

---

## License

This project is licensed under the MIT License.

---

## Author

Built with ❤️ using Python and Gemini.
