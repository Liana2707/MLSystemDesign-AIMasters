FROM openjdk:17-slim

USER root

RUN apt-get update
RUN apt-get install -y python3 python3-pip python3-dev
RUN pip3 install --upgrade pip
RUN apt-get install -y curl wget unzip zip

RUN pip3 install pyspark findspark

RUN mkdir -p /data/input /data/output

RUN wget -q https://files.grouplens.org/datasets/movielens/ml-latest-small.zip -O /tmp/ml-latest-small.zip
RUN unzip -q /tmp/ml-latest-small.zip -d /tmp/
RUN mv /tmp/ml-latest-small/* /data/input/
RUN rm -rf /tmp/ml-latest-small.zip /tmp/ml-latest-small

COPY script.py /script.py
COPY start.sh /start.sh

RUN chmod +x /start.sh

VOLUME /data/output

CMD ["python3", "/script.py"]