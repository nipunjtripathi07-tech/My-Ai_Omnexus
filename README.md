🤖 Omnexus AI

An AI-powered research assistant that searches, retrieves, and summarizes information.

Omnexus AI combines Google's FLAN-T5 model, Wikipedia, and DuckDuckGo search to help users explore topics through a simple interactive interface.

🌐 "Try the Live Demo" (https://omnexusai.streamlit.app/)

📦 "GitHub Repository" (https://github.com/nipunjtripathi07-tech/My-Ai_Omnexus)

✨ Features

- 🧠 AI Summarization: Uses Google's FLAN-T5-base model.
- 🌍 Information Retrieval: Searches Wikipedia for relevant information.
- 🔎 Web Search Fallback: Uses DuckDuckGo when Wikipedia doesn't return information.
- 💬 Interactive Interface: Ask questions through a Streamlit interface.
- 📖 Retrieved Context: Inspect the information used to generate an answer.

🛠️ Tech Stack

- Python
- Streamlit
- Hugging Face Transformers
- FLAN-T5
- PyTorch
- Wikipedia API
- DuckDuckGo Search

🚀 Getting Started

1. Clone the repository

git clone https://github.com/nipunjtripathi07-tech/My-Ai_Omnexus.git

2. Enter the project directory

cd My-Ai_Omnexus

3. Install dependencies

pip install -r requirements.txt

4. Run Omnexus AI

streamlit run "simple bot.py"

⚠️ Limitations

Omnexus AI is an ongoing learning and development project. Please keep the following limitations in mind:

- AI Accuracy: FLAN-T5 may generate incorrect, incomplete, or misleading answers.
- Source Reliability: Retrieved information depends on the availability and accuracy of Wikipedia and DuckDuckGo results.
- Context Limitations: Answers are based on the information retrieved for the current query and may lack deeper context.
- No Guaranteed Real-Time Accuracy: Search results may not always reflect the latest information.
- Experimental Project: The application is still being improved, so occasional errors or unexpected responses may occur.

Always verify important information using reliable sources.


🤝 Contributing

Contributions, suggestions, and feedback are welcome!

If you would like to help improve Omnexus AI:

1. Fork this repository.
2. Create a new branch for your changes.
3. Make your improvements or fix an issue.
4. Test your changes to ensure everything works.
5. Submit a Pull Request with a clear description of your changes.

You can also contribute by:

- Reporting bugs through GitHub Issues.
- Suggesting new features.
- Improving the user interface.
- Helping improve answer accuracy.
- Improving documentation.

Every meaningful contribution helps make Omnexus AI better!

Thank you for supporting the project. 🚀

⚙️ How It Works

1. The user enters a question.
2. Omnexus searches Wikipedia for relevant information.
3. If Wikipedia doesn't return usable information, it tries DuckDuckGo.
4. Retrieved context is passed to FLAN-T5.
5. The generated answer is displayed in the interface.

🔭 Future Roadmap

- [ ] Voice input and speech output
- [ ] Conversation memory
- [ ] Source links and references
- [ ] Improved answer accuracy
- [ ] Better user interface
- [ ] More advanced AI models

👨‍💻 Developer

Created by Nipunj Tripathi, a student developer interested in Python, Artificial Intelligence, and Machine Learning.

Omnexus AI is an ongoing learning and development project.

⭐ Support the Project

If you find Omnexus AI useful, consider giving the repository a star!

Your feedback and suggestions are welcome. Contributions are appreciated.
