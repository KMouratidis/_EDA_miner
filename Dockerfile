# our base image
FROM python:3.6

# Get the latest version of pip
RUN pip install --upgrade pip

# Get the necessary dependencies for pygraphviz
RUN apt-get update
RUN apt-get install gcc libgraphviz-dev graphviz -y --fix-missing

# copy files required for the app to run
COPY ./ /usr/src/app/

# tell the port number the container should expose
EXPOSE 8050

# Install requirements
WORKDIR /usr/src/app/
RUN pip install -r requirements.txt

# run the application
WORKDIR /usr/src/app/EDA_miner
CMD ["gunicorn", "wsgi:application"]
