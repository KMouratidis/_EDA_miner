# our base image
FROM python:3.6

# Get the latest version of pip
RUN pip install --upgrade pip

# Get the necessary dependencies for pygraphviz
RUN apt-get update
RUN apt-get install gcc libgraphviz-dev graphviz -y --fix-missing

# copy files required for the app to run
COPY ./ /usr/src/app/

# Install requirements
WORKDIR /usr/src/app/
RUN pip install -r requirements.txt

# tell the port number the container should expose
EXPOSE 8000

# Load environment variables
RUN source .env

# Create a user database
WORKDIR /usr/src/app/EDA_miner
RUN python users_mgt.py

CMD ["gunicorn", "wsgi:application"]
