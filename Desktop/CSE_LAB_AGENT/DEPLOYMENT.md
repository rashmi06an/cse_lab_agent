# 🚀 CSE Lab Assistant AI: Deployment Guide

Follow these steps to deploy the AI Lab Assistant to Streamlit Cloud.

## 1. Prerequisites
- A GitHub account.
- An OpenAI API Key.
- `lab_document.pdf` in the project root.

## 2. Step-by-Step Deployment (Streamlit Cloud)

### Step A: Push to GitHub
1. Create a new repository on GitHub (e.g., `cse-lab-ai-assistant`).
2. Initialize git in your local project folder:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: CSE Lab Assistant"
   ```
3. Push your code to GitHub:
   ```bash
   git remote add origin <your-github-repo-url>
   git branch -M main
   git push -u origin main
   ```

### Step B: Deploy on Streamlit
1. Go to [share.streamlit.io](https://share.streamlit.io) and log in with GitHub.
2. Click **"Create app"**.
3. Select your repository, branch (`main`), and main file (`app.py`).
4. **CRITICAL:** Click **"Advanced settings..."**.
5. In the **Secrets** section, add your OpenAI API Key:
   ```toml
   OPENAI_API_KEY = "your-api-key-here"
   ```
6. Click **"Deploy!"**.

---

## 🛡️ Security Best Practices Checklist

- [x] **No Hardcoded Secrets:** Ensure `OPENAI_API_KEY` is loaded from environment variables/secrets.
- [x] **Input Filtering:** The code detects and blocks keywords like `password`, `key`, `credentials`.
- [x] **Domain Restriction:** The system prompt instructs the LLM to only answer from the provided lab documentation.
- [x] **HTTPS Enabled:** Streamlit Cloud automatically provides HTTPS for secure communication.
- [x] **Safe Deserialization:** Used `allow_dangerous_deserialization=True` with FAISS ONLY for trusted local index files.
- [ ] **Regular Audits:** Periodically check the `lab_document.pdf` for any sensitive info that should be removed.
- [ ] **Rate Limiting:** Consider implementing rate limiting if the app becomes widely used by students.

---

## 🛠️ Troubleshooting
- **ModuleNotFoundError:** Ensure all packages are listed in `requirements.txt`.
- **API Key Error:** Double-check the Secrets section in Streamlit Cloud.
- **PDF Not Found:** Ensure `lab_document.pdf` is in the same directory as `app.py`.
