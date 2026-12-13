# ESNR Provider Eligibility Matrix

**Review date:** 2026-12-11  
**Status:** Initial candidate register; not a provider approval.

| Candidate | Persistent compute | VPN workload allowed | Public UDP / IP verified | Egress economics verified | Current decision |
|---|---|---|---|---|---|
| Oracle Cloud Always Free | AMD Micro and Ampere A1 VM quotas documented for home region | personal WireGuard gateway permission not established by reviewed sources | AMD Micro documentation describes one public IP and up to 50 Mbps; inbound UDP path not tested | up to 10 TB/month outbound transfer documented; overage pricing applies; region/account quotas still need review | CANDIDATE / UNVERIFIED |
| GitHub-hosted Actions | ephemeral job runner | not suitable as persistent gateway | not applicable | Actions quota applies | REJECTED as VPN server |
| Self-hosted runner | depends on owner machine | runner is not a server entitlement | depends on host | operator bears host/network costs | REJECTED as free cloud supply |
| Other free-tier providers | varies | must inspect provider terms | not verified | not verified | UNVERIFIED |
| User-owned Android/Linux device | only while powered and connected | depends on network/ISP and local law | often behind NAT/mobile carrier | uses existing connectivity; not guaranteed | OPTIONAL lab/fallback only |

## Oracle evidence notes
- Always Free compute is restricted to the tenancy home region; capacity errors may prevent allocation.
- The AMD VM.Standard.E2.1.Micro specification lists 1 GB RAM, 1/8 OCPU with burst capability, one VNIC/public IP, and up to 50 Mbps internet bandwidth.
- Oracle documents up to 10 TB/month of outbound transfer in Always Free. This is a quota, not unlimited bandwidth; usage above the free allowance can be billed.
- Oracle documents idle-instance reclamation based on low CPU/network utilization over seven days (and memory utilization for A1).
- The reviewed sources do not establish that a personal WireGuard egress gateway is expressly permitted under all applicable account/service terms. Obtain a direct policy determination before provisioning.
- Public IP documentation does not prove that inbound UDP/51820 is reachable end-to-end. Security-list, route, host firewall, ISP/carrier and live handshake checks remain required.

Official sources:
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- https://www.oracle.com/cloud/price-list/
- https://www.oracle.com/cloud/free/faq/

## Evidence requirements before approval
For every provider, record official pricing/terms URL, account eligibility, region, compute shape, public IP, inbound UDP test, outbound quota, idle/suspension policy, VPN/proxy restrictions, and budget controls.

A community list or tutorial is discovery input only; it is not sufficient evidence for provider eligibility.
