# Practical 3 - Batch vs Streaming Data Ingestion

## Objective
To compare periodic batch ingestion with real-time event streaming using Redpanda (Kafka API), Python, Docker, and Pandas.

## Tools Used
- Docker
- Redpanda
- Python
- Pandas
- Kafka-Python-NG
- Matplotlib

## Files
- producer.py
- consumer.py
- batch_processing.py
- user_logs.csv
- performance_report.csv
- comparison_chart.png

## Results
The streaming pipeline provided low-latency processing suitable for real-time applications, while the batch pipeline efficiently processed large datasets at scheduled intervals.

## Conclusion
Batch processing is suitable for periodic analytics, whereas streaming is ideal for applications requiring immediate event processing.