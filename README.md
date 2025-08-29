# Ning Archiver

A modern replacement for the discontinued Ning Archiver tool.  
Backs up all members, content, and media from a Ning Network.

## Setup
```bash
git clone https://github.com/YOUR-ORG/ning-archiver.git
cd ning-archiver
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python run.py
```

Archived content will be saved in `archive/` as JSON + media files.
