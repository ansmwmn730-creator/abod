#FROM python: 3.13.2-slim-bullseye

#ENV PIP_DISABLE_PIP_VERSION_CHECK 1
#ENV PYTHONDONTWRITEBYTECODE 1
#ENV PYTHONUNBEFFERD 1

#WORKDIR /code

#COPY ./requiremetns.txt
#RUN pip install -r requirements.txt

#COPY . .