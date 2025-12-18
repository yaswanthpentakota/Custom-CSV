# Custom CSV Reader and Writer

## Overview
This project implements a custom CSV reader and writer in pure Python.  
It handles commas, quotes, escaped quotes (`""`), and embedded newlines inside quoted fields.  
The reader streams rows one at a time using a state machine; the writer applies quoting and escaping rules automatically.

## Setup
```bash
git clone https://github.com/yaswanthpentakota/Custom-CSV.git
cd custom-csv
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -U pip