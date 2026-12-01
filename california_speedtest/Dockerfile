FROM python:3.12-alpine
RUN pip install --no-cache-dir speedtest-cli==2.1.3
COPY discover.py /discover.py
CMD ["python", "-u", "/discover.py"]
