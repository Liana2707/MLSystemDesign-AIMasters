#!/bin/bash

docker build -t movielens-spark .

mkdir -p spark_results

docker run --rm \
    -v $(pwd)/spark_results:/data/output \
    movielens-spark
