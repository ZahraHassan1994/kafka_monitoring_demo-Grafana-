# Kafka Monitoring Demo

A simple event-driven analytics pipeline built with Kafka, Kubernetes, Prometheus, and Grafana.

## Architecture

Fake Snowplow Events → Kafka → Consumer → Prometheus → Grafana

## Components

### Producer

Generates fake user events such as:

* page_view
* product_view
* add_to_cart
* checkout

### Kafka

Acts as the event streaming platform.

### Consumer

Consumes Kafka messages and exposes Prometheus metrics.

### Prometheus

Scrapes metrics from the consumer service.

### Grafana

Visualizes event metrics and monitoring dashboards.

## Technologies

* Python
* Apache Kafka
* Kubernetes (Minikube)
* Prometheus
* Grafana
* Docker

## Example Event

```json
{
  "event_id": "123",
  "user_id": "user_42",
  "event_name": "page_view"
}
```

## Learning Goals

* Event streaming with Kafka
* Producer and consumer patterns
* Metrics collection
* Kubernetes deployments
* Monitoring and observability
