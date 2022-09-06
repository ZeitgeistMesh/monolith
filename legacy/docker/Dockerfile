# syntax=docker/dockerfile:1
FROM python:3

RUN useradd -d /code pathogen
RUN mkdir /code
RUN chown pathogen:pathogen /code

RUN mkdir /venv
RUN chown pathogen:pathogen /venv

USER pathogen
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /code
COPY requirements.prod.txt /code/
RUN python -m venv /venv
RUN . /venv/bin/activate && pip install -r requirements.prod.txt
CMD . /venv/bin/activate && exec python /code/threshold