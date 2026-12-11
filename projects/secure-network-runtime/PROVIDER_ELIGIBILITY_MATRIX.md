# ESNR Provider Eligibility Matrix

**Review date:** 2026-12-11  
**Status:** Initial candidate register; not a provider approval.

| Candidate | Persistent compute | VPN workload allowed | Public UDP / IP verified | Egress economics verified | Current decision |
|---|---|---|---|---|---|
| Oracle Cloud Always Free | documented VM allowance | requires direct terms review | not verified for this deployment | current quota/region must be checked | CANDIDATE |
| GitHub-hosted Actions | ephemeral job runner | not suitable as persistent gateway | not applicable | Actions quota applies | REJECTED as VPN server |
| Self-hosted runner | depends on owner machine | runner is not a server entitlement | depends on host | operator bears host/network costs | REJECTED as free cloud supply |
| Other free-tier providers | varies | must inspect provider terms | not verified | not verified | UNVERIFIED |
| User-owned Android/Linux device | only while powered and connected | depends on network/ISP and local law | often behind NAT/mobile carrier | uses existing connectivity; not guaranteed | OPTIONAL lab/fallback only |

## Evidence requirements before approval
For every provider, record official pricing/terms URL, account eligibility, region, compute shape, public IP, inbound UDP test, outbound quota, idle/suspension policy, VPN/proxy restrictions, and budget controls.

A community list or tutorial is discovery input only; it is not sufficient evidence for provider eligibility.
