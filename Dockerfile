# syntax=docker/dockerfile:1
FROM python:3.10

RUN useradd -d /code pathogen
RUN mkdir /code
RUN chown pathogen:pathogen /code

RUN mkdir /venv
RUN chown pathogen:pathogen /venv

USER pathogen
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /code
COPY requirements.txt /code/
COPY docker/discord-patched.tgz /code/

RUN python -m venv /venv
RUN . /venv/bin/activate && pip install -r requirements.txt
# && python -m spacy download en_core_web_sm

RUN tar xf /code/discord-patched.tgz -C /venv/lib/python3.10/site-packages

CMD . /venv/bin/activate && exec python monolith.py