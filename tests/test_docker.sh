#!/bin/bash

# source: https://blog.jevsejev.io/2016/06/09/docker-image-tests/
dockerImageName=$1
dockerImagePath=$2
echo "Testing $dockerImageName..."

# Bail the script as soon as something is wrong. No need to execute further
set -eo pipefail

# Enable debug mode
[ "$DEBUG" ] && set -x

# test if docker image exists, else build it
if ! sudo docker inspect "$dockerImageName" &> /dev/null; then
    echo $'\timage does not exist! Building...'
    # cd where the image is
    cd "$(pwd)/$dockerImagePath"
    sudo docker build --rm -t $dockerImageName .
    false
fi

# Run the container and bootup the server
sudo docker run --rm $dockerImageName

echo "Testing successful."
