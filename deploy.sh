#!/bin/bash

git pull origin main

docker build -t s3-transfer .

docker stop s3-transfer-container || true
docker rm s3-transfer-container || true

docker run -d \
--name s3-transfer-container \
-e SOURCE_BUCKET=source-bucket-name \
-e DEST_BUCKET=destination-bucket-name \
s3-transfer