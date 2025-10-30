
after cloning api repo
cd into the repo folder
create venv
cmd: python -m venv venv
cmd: source venv/bin/activate or ./venv/bin/Activate.ps1 


install dependencies
cmd: pip install -r requirements.txt


run app server
uvicorn main:app --reload   (depends on mongodb instance: mongodb://localhost:27017)
