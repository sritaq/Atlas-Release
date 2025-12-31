# Release Checklist

## Pre-release
- [ ] Verify CI green (unit/integration)
- [ ] Verify dependency/security scan
- [ ] Confirm rollback plan + owners
- [ ] Validate release version + changelog
- [ ] Confirm approvals (CAB / change ticket if applicable)

## Release
- [ ] Tag created
- [ ] Deployment triggered
- [ ] Monitoring dashboards open
- [ ] Canary stage validated (error rate, latency)
- [ ] Production rollout completed

## Post-release
- [ ] Smoke tests passed
- [ ] Incident log updated (if any)
- [ ] Release notes published
- [ ] Metrics captured (lead time, MTTR)
