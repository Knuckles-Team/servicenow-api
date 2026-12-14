# Seam: the surface aggregator read (PIPE-GATES-R014.17)

Provider: pipelines PIPE-GATES-R014.17
Consumer: servicenow-api CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014

## Wire shape

The connector-surface audit's declaration reader reads
`servicenow_api/connector_contracts.py` and follows the in-package imports from
the declaration module, reading the declarations of every reachable
module with the same AST rules. The package keeps the served order in
modules inside its package and re-exports the declaration tuples from
the declaration module; the served surface is byte-identical to the
single-module form.

## Refusal codes

A cycle, a star import, a name the imported module does not bind, a
missing module, a module that does not parse or a dynamically
constructed tuple is refused with exit status 2 naming the module and
the line.

## Authoritative types

The reading rule: pipelines `PIPE-GATES-R014.17`. The declaration module
and its bound differential test: servicenow-api `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014`
(`tests/test_surface_aggregator.py`, planned).

## Test vectors

`tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical`
(planned): the served surface reads byte-identical through the
declaration module alone and through the aggregator's reachable modules.
