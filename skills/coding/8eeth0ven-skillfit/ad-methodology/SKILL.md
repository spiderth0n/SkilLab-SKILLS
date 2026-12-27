---
name: ad-methodology
description: 'The order of operations for an Active Directory penetration test: setup, collection, exploitation, post-processing. Use this whenever you are planning or driving an AD assessment and need to know what to run before what and why (map before you exploit; harvest easy credentials before spraying to avoid lockouts; collect the graph before you reason about paths). Covers phase sequencing with standard tooling: netexec/nxc, impacket, certipy, bloodyAD, kerbrute, BloodHound CE. Invoke it at the start of an engagement, when deciding the next phase, or when a step feels out of order.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, 8eeth0ven-skillfit, 8eeth0ven-skillfit
  tier: coding
  category: 8eeth0ven-skillfit
  origin: imported
  source_url: https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/library/ADScanPro__Claude-AD/ad-methodology
  source_license: MIT
  source_author: SkillFit contributors
---

# AD Methodology

> Discovered in 8eeth0ven/skillfit skill, imported from [8eeth0ven/skillfit](https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/library/ADScanPro__Claude-AD/ad-methodology) (MIT, by SkillFit contributors) and normalised for SkilLab.

## When to use

- Use when deciding the next phase, or when a step feels out of order.
- Not for: requests outside discovered in 8eeth0ven/skillfit. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### AD Pentest Methodology: Phase Order

A domain assessment is not a bag of tricks you run in random order. The order is the
craft. Enumeration feeds exploitation; a credential harvested cheaply saves you a spray
that locks accounts; a graph collected once tells you which of a hundred possible attacks
actually reaches Domain Admin. Run the phases in order and each one narrows the next.

Four phases, in sequence:

1. **Setup**: reachability, name resolution, environment posture, first credentials.
2. **Collection**: topology, trusts, directory objects, hosts, shares. Read, do not touch.
3. **Exploitation**: attack-path discovery, then cheap wins, then spraying, then hunting.
4. **Post-processing**: consolidate loot, re-collect as the owned set grows, report.

The rest of this skill is what happens inside each phase and why that order holds.

---

#### Phase 1: Setup

You cannot attack a DC you cannot reach, resolve, or authenticate against. Get these
four things straight before anything else.

##### 1.1 Reachability and DNS

The DC is the DNS server for the domain. If your resolver does not point at it,
`corp.local`, `dc01.corp.local` and SRV records will not resolve, and half your tools
fail with confusing errors that look like auth problems.

```bash
# Point resolution at the DC, confirm the domain answers
nslookup -type=SRV _ldap._tcp.dc._msdcs.corp.local <dc_ip>
nxc smb <dc_ip>                      # confirms host up + prints domain/hostname/OS
```

Kerberos also needs FQDNs. Add the DC to `/etc/hosts` (`<dc_ip> dc01.corp.local dc01`)
so short names and IPs both resolve to the canonical FQDN. This one step prevents a
whole class of Kerberos SPN failures later (see `ad-environment-constraints`).

##### 1.2 Clock sync

Kerberos rejects tickets when client and DC differ by more than five minutes
(`KRB_AP_ERR_SKEW`). Sync before you touch Kerberos.

```bash
sudo ntpdate <dc_ip>        # or: sudo rdate -n <dc_ip>
```

##### 1.3 Environment posture: detect before you authenticate

Fingerprint the environment's hardening before you pick an auth path. Whether NTLM is
disabled, whether the KDC is AES-only, whether LDAP signing / channel binding is
required, whether LDAPS is even listening. Every one of these changes which command
will work and which will silently fail. Probe it first, then choose Kerberos vs NTLM,
LDAPS vs LDAP, RC4 vs AES accordingly. The full catalogue of constraints and how to
read them lives in `ad-environment-constraints`; the point here is that posture
detection belongs in setup, not as an afterthought when a bind fails.

```bash
# Cheap unauthenticated fingerprint of the target surface
nxc smb <dc_ip> --gen-relay-list relaytargets.txt   # SMB signing posture across hosts
nxc ldap <dc_ip>                                     # LDAP/LDAPS reachability + null bind behaviour
```

##### 1.4 First credentials

Everything downstream is gated on having *a* foothold identity. Before you assume you
have none, try the credential-free vectors that frequently yield one:

- **Anonymous / null-session enumeration** of users (RID cycling) to build a username list.
- **AS-REP roasting** against accounts with pre-auth disabled: no password needed.
- **Responder / LLMNR-NBNS poisoning** to capture a NetNTLM hash.

```bash
# RID-cycle a user list from a null session, then feed AS-REP roasting
nxc smb <dc_ip> -u '' -p '' --rid-brute > rids.txt
GetNPUsers.py corp.local/ -usersfile users.txt -dc-ip <dc_ip> -no-pass -format hashcat
```

You leave setup with: reachable DC, working resolution, clock in sync, a read on the
posture, and ideally one credential or hash to work with.

---

#### Phase 2: Collection

Map before you exploit. This is the rule that separates a professional assessment from
flailing. You collect the entire directory and network picture *first*, reason over it,
and only then act, because the graph tells you which attacks are worth attempting and
which lead nowhere. Collection is read-only: LDAP queries, SAMR lookups, share listings.
Nothing here changes state on the target.

##### 2.1 Topology and trusts

Before enumerating one domain, learn the shape of the forest. A trust can make a
credential from domain A the key to domain B, and a path that looks blocked inside one
domain is trivial across a trust.

```bash
nxc ldap <dc_ip> -u user -p pass -M enum_trusts
nxc ldap <dc_ip> -u user -p pass --dc-list      # enumerate DCs in the domain
```

##### 2.2 Directory collection: the BloodHound graph

Collect the object graph once, in full. Users, groups, computers, ACLs, sessions, GPOs,
delegation: this is the single most valuable artifact of the engagement, because attack
paths are computed *from* it. BloodHound CE (Apache-2.0, genuinely open source) ingests
the collector output and lets you query low-priv → Domain Admin routes.

```bash
# Python collector (bloodhound-ce-py): LDAP + SMB collection into JSON for BloodHound CE
bloodhound-ce-python -u user -p pass -d corp.local -ns <dc_ip> -c All --zip

# or netexec's built-in BloodHound module
nxc ldap <dc_ip> -u user -p pass --bloodhound --collection All --dns-server <dc_ip>
```

Request only the attributes you need and spread queries over time. BloodHound-style
collection has a well-known LDAP signature that MDI and ATA detect (see
`ad-opsec-telemetry`).

##### 2.3 LDAP / SAMR / shares

Fill in the detail the graph does not capture on its own:

```bash
# Users, descriptions (passwords are routinely left in the description field), pwd policy
nxc smb <dc_ip> -u user -p pass --users
nxc ldap <dc_ip> -u user -p pass -M get-desc-users
nxc smb <dc_ip> -u user -p pass --pass-pol            # read lockout threshold BEFORE spraying

# Share inventory across the estate
nxc smb <targets> -u user -p pass --shares
```

Reading the password policy here is not optional. The lockout threshold you learn in
this phase is what makes spraying safe in the next one.

##### 2.4 Host and identity inventory

Port-scan the in-scope range, inventory which hosts run SMB/WinRM/RDP/MSSQL, and record
reachability so the exploitation phase does not waste workers on dead hosts.

```bash
nxc smb <cidr> --gen-relay-list live.txt      # live SMB hosts
nxc smb <targets> -u user -p pass             # OS/signing/domain per host, one pass
```

You leave collection with: the trust map, a full BloodHound graph, user/share
inventories, the password policy, and a live-host list.

---

#### Phase 3: Exploitation

Now you act, and the order inside this phase matters as much as the phase order itself.

##### 3.1 Attack-path discovery first

Before running a single exploit, ask the graph what is reachable. Mark the identities you
already control as owned in BloodHound and query shortest paths to Domain Admins, to
Tier-0 assets, and to any high-value target. This turns "try everything" into "run the
three techniques that are actually on a path to DA." Reasoning over the graph before
touching a DC is the whole reason collection came first.

##### 3.2 Cheap credential wins before spraying

Harvest credentials that cost nothing and lock nothing before you ever send a spray.
These read from data you already collected or query the DC gently:

- **Timeroast**: recover machine-account hashes via NTP (no auth, no lockout risk).
- **LDAP descriptions / userPassword**: passwords left in object attributes.
- **GPP passwords**: the cPassword in `Groups.xml` on SYSVOL, AES-decryptable with a
  published key.
- **GPP autologin**: plaintext autologon creds in registry.pol / SYSVOL.

```bash
# GPP cPassword from SYSVOL: read-only, no lockout risk
Get-GPPPassword.py -no-pass corp.local/ -dc-ip <dc_ip>
nxc smb <dc_ip> -u user -p pass -M gpp_password -M gpp_autologin
```

Every credential you win here is one you did not have to guess, and none of them can
lock an account. Do this before spraying, always.

##### 3.3 Spraying: measured, after you know the policy

Only now do you spray, and only because you read the lockout policy in collection.
Spraying blind is how you lock out real accounts and burn the engagement. Try, in order
of decreasing safety:

- **pre2k**: pre-Windows-2000 computer accounts whose password equals the lowercased
  hostname (no user lockout at stake).
- **blank passwords**: accounts with an empty password.
- **username-as-password**: the account name as its own password.
- **credential reuse**: a password you already recovered, sprayed across other accounts.

```bash
# ONE password across all users, staying under the lockout threshold you read earlier
nxc smb <dc_ip> -u users.txt -p 'Winter2026!' --continue-on-success
# check pre2k accounts specifically
nxc smb <dc_ip> -u computers.txt -p '' --pre2k
```

Cap attempts per account below the threshold, and leave a window before lockout resets.
Spraying is a controlled action, not a brute-force.

##### 3.4 Share and credential hunting

With more identities in hand, spider the shares you inventoried for secrets: config files
with connection strings, scripts with embedded passwords, KeePass databases, private keys.
Bound the spider by depth, time, and file count per share so you do not run for hours or
trip DLP.

```bash
nxc smb <targets> -u user -p pass -M spider_plus       # controlled recursive share hunt
```

Each new credential feeds back to 3.1: mark it owned, re-query the graph, repeat. The
exploitation phase is a loop, not a straight line: collect, reason, act, re-collect.

---

#### Phase 4: Post-processing

- **Consolidate loot**: every credential, hash, ticket, and secret in one place, tagged
  with where it came from and what it unlocks.
- **Re-collect as ownership grows**: a credential that gives you a new session changes the
  graph. Re-run collection so path discovery sees the new reality.
- **Verify the path end-to-end**: confirm the low-priv → Domain Admin route actually
  works, rather than assuming the graph edge is exploitable.
- **Report**: findings, the proven path, evidence, and remediation. Map each technique to
  the compliance controls it touches (see `compliance-mapping`), and document the
  telemetry each step generated so the client can correlate with their own logs (see
  `ad-opsec-telemetry`).

---

#### Why this order, in one paragraph

Setup makes the target reachable and gives you a foothold identity. Collection turns the
domain into a graph you can reason over, and reading the password policy here is what
makes later spraying safe. Exploitation starts by asking the graph what is worth doing,
then takes the credentials that cost nothing before the ones that risk lockout, then
sprays only within the known policy, then hunts with every identity gained, looping back
to re-reason each time ownership grows. Post-processing proves the path and writes it up.
Skip a phase or run one out of order and you either miss the path that was in front of
you or lock out the accounts that would have led you to it.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Next options:
1. <refine or extend this result>
2. <a related follow-up task>
3. <hand off to a neighbouring SkilLab skill>
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Source and licence

Adapted from 8eeth0ven/skillfit, file library/ADScanPro__Claude-AD/ad-methodology/SKILL.md, at commit cfa99770bbfa. Licence: MIT. Copyright SkillFit contributors. See LICENSE.txt or the repo's licenses/ folder.
