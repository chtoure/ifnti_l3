FROM python:3.8-slim

LABEL MAINTAINER="GOJO"
LABEL APP_NAME="GESCO"

WORKDIR /app

COPY . .

VOLUME app_volume

RUN pip install -r requirements.txt

ENV FOUNDATION_PATH="/usr/local/lib/python3.8/site-packages/foundation"

COPY ./replace_file/urls.py $FOUNDATION_PATH/urls.py

COPY ./replace_file/base.html $FOUNDATION_PATH/templates/foundation/base.html

#RUN python3 manage.py makemigrations
#RUN python3 manage.py migrate



#ENTRYPOINT ["python", "manage.py", "runserver", "0.0.0.0:8080"]
