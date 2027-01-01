Involves terraform to create AWS service instances on floci.

Using golang or any language to interact with any floci AWS services such as rabbit MQ.

## Bedrock Runtime

Floci provides the Bedrock Runtime API; Terraform does not provision a model runtime. The Compose setup exposes Floci at `http://localhost:4566`, which is the endpoint already configured in `flociBedrock/bedrock_emulate.py`.

Configure the Floci Bedrock Runtime proxy settings in `.env`, start Floci with `docker compose up -d floci`, then run the example with `python flociBedrock/bedrock_emulate.py`. The proxy backend forwards `Converse` requests to the configured OpenAI-compatible model backend.

## Valkey

`aws_elasticache_replication_group.flociElasticCache` provisions one non-clustered Valkey node on port `6379`, matching the address used by `flociElasticCache/valkeyClient.go`. Apply just this resource with `terraform apply -target=aws_elasticache_replication_group.flociElasticCache -var-file=terraform.tfvars`. Floci stores this cache state in memory, so recreating the Floci container clears it; apply the resource again before testing.
