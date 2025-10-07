FROM python:3.10-bullseye

RUN apt-get update --fix-missing && apt-get install -y --no-install-recommends \
	gcc \
	libpq-dev \
 && apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . /app/

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
