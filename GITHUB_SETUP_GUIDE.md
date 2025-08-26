# GitHub Repository Setup Guide

This guide will help you upload the Transcript Quote Puller app to a new GitHub repository.

## Prerequisites

1. **Install Git** (if not already installed):
   - Download from: https://git-scm.com/downloads
   - Or install via package manager:
     - Windows: `winget install Git.Git` or download from the website
     - macOS: `brew install git`
     - Linux: `sudo apt-get install git` (Ubuntu/Debian)

2. **Create a GitHub account** (if you don't have one):
   - Go to: https://github.com
   - Sign up for a free account

## Step-by-Step Instructions

### 1. Create a New Repository on GitHub

1. Go to https://github.com and sign in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Fill in the repository details:
   - **Repository name**: `transcript-quote-puller` (or your preferred name)
   - **Description**: `A Streamlit web application for extracting verbatim quotes from transcript documents`
   - **Visibility**: Choose Public or Private
   - **Initialize with**: Check "Add a README file"
   - **Add .gitignore**: Select "Python"
   - **Choose a license**: Select "MIT License"
5. Click "Create repository"

### 2. Clone the Repository Locally

Open your terminal/command prompt and run:

```bash
# Replace YOUR_USERNAME with your GitHub username
git clone https://github.com/YOUR_USERNAME/transcript-quote-puller.git
cd transcript-quote-puller
```

### 3. Copy Project Files

Copy all the project files from your current directory to the cloned repository:

**Files to copy:**
- `transcript_quote_app.py`
- `requirements.txt`
- `README_transcript_app.md`
- `test_transcript_app.py`
- `setup.py`
- `.gitignore` (replace the auto-generated one)
- `LICENSE` (replace the auto-generated one)
- `.github/workflows/ci.yml`

### 4. Update Configuration Files

1. **Update `setup.py`**:
   - Replace `"Your Name"` with your actual name
   - Replace `"your.email@example.com"` with your email
   - Replace `"yourusername"` in the URL with your GitHub username

2. **Rename README** (optional):
   ```bash
   mv README_transcript_app.md README.md
   ```

### 5. Add and Commit Files

```bash
# Add all files to git
git add .

# Commit the changes
git commit -m "Initial commit: Transcript Quote Puller app

- Streamlit web application for quote extraction
- PDF and DOCX document support
- Intelligent search with exact match and synonym fallback
- Quote polishing functionality
- Comprehensive documentation and tests"
```

### 6. Push to GitHub

```bash
# Push to the main branch
git push origin main
```

### 7. Verify the Upload

1. Go to your GitHub repository page
2. You should see all the files uploaded
3. Check that the README displays correctly

## Optional: Set Up GitHub Pages

If you want to create a project website:

1. Go to your repository on GitHub
2. Click "Settings" tab
3. Scroll down to "Pages" section
4. Under "Source", select "Deploy from a branch"
5. Choose "main" branch and "/docs" folder
6. Click "Save"

## Optional: Set Up Streamlit Cloud Deployment

1. Go to https://share.streamlit.io/
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository: `transcript-quote-puller`
5. Set the main file path: `transcript_quote_app.py`
6. Click "Deploy"

## Repository Structure

Your repository should look like this:

```
transcript-quote-puller/
├── .github/
│   └── workflows/
│       └── ci.yml
├── transcript_quote_app.py
├── requirements.txt
├── README.md
├── test_transcript_app.py
├── setup.py
├── .gitignore
├── LICENSE
└── GITHUB_SETUP_GUIDE.md
```

## Troubleshooting

### If Git is not recognized:
- Make sure Git is installed and added to your system PATH
- Restart your terminal/command prompt after installation

### If you get authentication errors:
- Set up SSH keys or use GitHub CLI
- Or use GitHub Desktop for a GUI approach

### If files are not showing up:
- Make sure you're in the correct directory
- Check that files were copied correctly
- Verify the `.gitignore` file isn't excluding important files

## Next Steps

After uploading to GitHub:

1. **Add collaborators** (if working with a team)
2. **Set up branch protection** for the main branch
3. **Create issues** for future improvements
4. **Add project description** and topics on GitHub
5. **Share the repository** with others

## Support

If you encounter any issues:
1. Check GitHub's documentation: https://docs.github.com/
2. Search for similar issues on Stack Overflow
3. Create an issue in your repository for tracking

---

**Congratulations!** Your Transcript Quote Puller app is now on GitHub and ready to be shared with the world! 🎉
