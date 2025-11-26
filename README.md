# PDF Maker

Little web app, allows up to 50MB of images to be converted into a pdf file. It runs locally with Flask.

## Features

- Drag and drop images (HEIC, JPG, JPEG, PNG)
- Add files in batches
- Reorder by dragging the list
- Remove individual files or clear everything
- Customize PDF file name
- Shows how many files you picked and rough total size

## How to run it

1. Clone the repo:

   bash
   
   git clone https://github.com/rak666x/pdfmaker.git
   
   cd pdfmaker

3. (Optional) Create and activate a virtualenv:

   py -m venv .venv
   
   .venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Run the app:

   py app.py

6. Open your browser and go to:

   http://127.0.0.1:5000
