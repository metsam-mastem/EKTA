# ESNR Free Infrastructure Sourcing Strategy

**Version:** 0.1.0  
**Status:** PROPOSED  
**Cost policy:** zero-cost by default; no paid fallback without explicit owner approval.

## 1. Core decision
GitHub is the source-control and automation plane, not the VPN data plane. GitHub-hosted Actions runners are ephemeral job workers and must not be used as persistent VPN gateways, public proxies, or traffic relays. Self-hosted runners are also automation workers; their machine and network costs remain the operator's responsibility.

## 2. Infrastructure roles

| Layer | Candidate | Intended role | Cost / availability caveat |
|---|---|---|---|
| Source of truth | GitHub repository | versioned code, policies, endpoint inventory templates | not a compute host |
| CI/CD | GitHub Actions | tests, Terraform fmt/validate/plan, health checks, approved deployment orchestration | runner lifetime and quotas; not a persistent tunnel |
| IaC | Terraform + OCI provider | reproducible VM/network configuration | resources may incur charges if outside Always Free limits |
| Primary compute candidate | Oracle Cloud Always Free | WireGuard Linux gateway | capacity is region-dependent; idle instances may be reclaimed; verify quotas and egress terms |
| Secondary candidate | another provider's legitimate free tier or user-owned hardware | independent failover | only after official terms, public IP, UDP reachability, egress limits and persistence are verified |
| VPN data plane | WireGuard | encrypted client-to-gateway tunnel | software is free; server, bandwidth and IP are not automatically free |
| Monitoring | scheduled Actions + external uptime checks where permitted | endpoint health and alerting | monitoring cannot itself restore an unavailable provider |

## 3. Free-tier eligibility gate
Do not classify a resource as free until all of these are checked against the provider's current official terms:
- persistent VM allowed (not a sleeping application/container);
- public IPv4 or viable IPv6 path available;
- inbound UDP port required by WireGuard is permitted;
- outbound bandwidth/egress quota and overage behavior are known;
- account verification requirements and regional capacity are understood;
- VPN, tunneling, proxy and personal-use workloads are not prohibited;
- idle reclamation, suspension and account termination rules are understood;
- billing alerts, budgets and quota caps are configured where available.

If any requirement is unknown, status is `UNVERIFIED`; do not provision.

## 4. OCI candidate
Oracle documents Always Free compute including up to two AMD micro VMs and a pooled Ampere A1 allowance of 1,500 OCPU-hours and 9,000 GB-hours per month (equivalent to 2 OCPUs and 12 GB RAM when used fully). Resources must be created in the tenancy's home region. Capacity errors can prevent provisioning. Oracle also documents idle-instance reclamation based on low CPU, network and (for A1) memory utilization over a seven-day period.

These are provider-published limits, not an ESNR uptime, bandwidth, VPN-use or capacity guarantee. Verify current Oracle terms and networking/egress limits before use. Do not generate artificial traffic to evade idle reclamation.

Official references:
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- https://www.oracle.com/cloud/free/

## 5. GitHub Actions responsibilities
Allowed:
- lint and test the application and infrastructure code;
- validate Terraform and produce a plan for review;
- run bounded endpoint health checks;
- publish non-secret build artifacts;
- deploy only through a protected GitHub Environment after explicit owner approval;
- rotate endpoint inventory metadata without exposing credentials.

Not allowed:
- keep a VPN process running after a workflow job ends;
- use hosted runners as a public VPN/proxy endpoint;
- evade Actions quotas, terms, or provider restrictions;
- store private keys, provider API secrets, or live WireGuard profiles in repository files or artifacts.

Official references:
- https://docs.github.com/en/actions/concepts/runners/github-hosted-runners
- https://docs.github.com/en/actions/concepts/billing-and-usage
- https://docs.github.com/en/actions/concepts/runners/self-hosted-runners

## 6. Cost and safety controls
- Default monthly spend ceiling: EUR 0; any paid resource requires separate explicit approval.
- Never configure automatic paid scaling or paid fallback.
- Use provider budgets/quotas where supported; budget alerts are not always hard spending caps.
- Keep cloud credentials in GitHub Actions secrets or OIDC federation; prefer short-lived credentials.
- Require protected-environment approval for every infrastructure apply or destructive action.
- Terraform state must be stored in a secured backend; never commit state, plans containing secrets, or credentials.
- Do not use public repositories for secrets or private endpoint configuration.

## 7. Redundancy reality
A single free VM is a single point of failure. Two VMs in one provider/region do not protect against provider or regional outage. Genuine failover requires independently reachable endpoints in separate failure domains. No free-tier design can promise uninterrupted connectivity; failover may briefly interrupt active flows.

## 8. Decision states
- `CANDIDATE`: identified, not checked.
- `UNVERIFIED`: official terms or network requirements incomplete.
- `ELIGIBLE`: official terms and technical prerequisites checked.
- `PROVISIONED`: resource created with approval.
- `HEALTHY`: endpoint passed live tunnel and routing tests.
- `SUSPENDED`: unavailable or provider-suspended.
- `REJECTED`: terms or technical requirements not met.

No candidate may be marked ELIGIBLE, PROVISIONED or HEALTHY without evidence.
