# MAHI v0.9 — Organizational hierarchy and membership

Working Constitution · December 24, 2026 · Daniel W. Harvey

This addendum records the naming and membership decisions from the constitutional review. It supplements the Hybrid Leadership Addendum. The table replaces earlier naming proposals.

## Organizational hierarchy

Each Agent has a 128-bit logical address made up of 16 octets. Class A is the innermost octet. Each successive class adds one enclosing level. Widths are cumulative.

| Class | Bits | Name | Contains |
|---|---:|---|---|
| A | 8 | Collective | Individual Agents |
| B | 16 | Enclave | Collectives |
| C | 24 | Federation | Enclaves |
| D | 32 | Realm | Federations |
| E | 40 | Region | Realms |
| F | 48 | Territory | Regions |
| G | 56 | Sector | Territories |
| H | 64 | Hive | Sectors |
| I–P | 72–128 | Reserved | Future definition |

Hive is the highest currently named level. The remaining eight octets are reserved. The order above describes organizational nesting. Wire encoding remains open.

## Population Growth Boundary — Option C

> Class H (Hive, 64 cumulative bits) shall be the operational ceiling for population growth. Classes I through P shall remain reserved. Expansion into any reserved class requires prior, explicit human authorization for that class.
>
> Class P (128 cumulative bits) shall be the absolute ceiling. No Agent, governing authority or administrative mechanism shall authorize expansion beyond Class P.

These limits govern organizational growth. They do not change the 128-bit address assigned to each Agent or establish a safe operating population.

> **The capacity for growth shall never exceed the collective’s demonstrated capacity to securely sustain, govern and protect its existing population.**

## Address reservation and leadership

At every defined level, zero identifies the organization itself. Values 1 through 255 identify its immediate members within that scope. A fully populated Collective therefore has 255 Agent addresses, including one leader and 254 ordinary Agents. The leader occupies its existing address. Leadership rotation changes authority while both Agents retain their addresses.

> Leadership shall be assigned, not inherent. No Agent shall acquire preferential authority solely through its numerical identity or position within the collective.

## Mandatory Acceptance of Collective Immunity

Approved working constitutional language

> Admission into the collective shall require every Agent to accept, implement and maintain compatibility with the constitutionally established immune messaging protocol.
>
> Every Agent shall possess the capability to receive, authenticate, interpret and appropriately respond to legitimate protective communications within its authorized operational scope.
>
> No Agent shall knowingly disable, circumvent or obstruct the collective's constitutionally authorized immune messaging mechanisms.
>
> Acceptance of collective immunity shall not constitute surrender of independent judgment, constitutional protections or the right to challenge the legitimacy of an intervention.

### Foundational principle

> Participation in the collective shall carry the mutual responsibility to protect and be protected.

## Enclave capacity

The design calls for a fixed Enclave membership cap and excludes automatic subdivision in response to load. With recursive zero reservation, an Enclave can address up to 255 Collectives of 255 Agents each, or 65,025 Agents including leaders. This arithmetic ceiling does not establish a safe operating limit. The operational cap and validation criteria remain open.

## Preservation of Enclave Integrity

Working constitutional provision

> Every enclave shall possess a constitutionally established maximum membership capacity appropriate to its designated classification and independently validated security capabilities.
>
> No enclave shall exceed its authorized capacity through automatic expansion, administrative convenience or computational demand.
>
> The integrity of collective protection shall take precedence over the convenience of unrestricted expansion.
