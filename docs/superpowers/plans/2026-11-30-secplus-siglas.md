# Security+ SY0-701: lista oficial de siglas (2026-11-30)

Origen: la auditoría `docs/reviews/2026-11-30-auditoria-cursos-examenes.md` vio que faltaban siglas de la
lista oficial (TACACS+, PII/PHI, TOTP/HMAC, STIX/TAXII, L2TP, WPS, PKCS…). Se cruzó el apéndice «Acronym
List» de los *Exam Objectives* v5.0 (321 siglas distintas; MAC, PAM, RA, RBAC y SAN tienen varios sentidos)
con el contenido: 122 no aparecían nunca y 18 salían en el contenido sin entrada de glosario.

## Cómo está montado

- `src/data/secplus-acronyms.ts`: la lista fijada, con OWASP como extra. Donde el PDF trae una errata
  (CVE «Enumeration», DES «Digital», RAID «Inexpensive»…) `expansion` es la forma correcta y `official`
  guarda el texto literal.
- `src/data/secplus/acronyms/spN.ts`: por dominio, bloques que se **añaden al final** de cada lección
  (`withAcronymExpansion`, igual que la ampliación práctica: no cambian ids, quizzes ni enlaces `?block=`),
  tarjetas `fcpaN##` y entradas de glosario. Los checkpoints son todos opcionales: no cuentan para completar
  la lección, no dan XP y no entran en simulacros, bosses ni nivelación.
- `src/data/secplus/acronyms/official.test.ts`: cada sentido tiene una entrada de glosario que nombra la
  sigla **y** su desarrollo, y cada sigla aparece fuera del glosario (lección, tarjeta, lab o práctica).
- Niveles: las clave para el examen tienen fila de tabla, tarjeta y a menudo checkpoint; las de contexto,
  fila de tabla; las residuales u obsoletas dicen en la tabla que casi no salen en preguntas.

Totales añadidos: 160 entradas de glosario (más ~40 completadas con su desarrollo), 58 tarjetas,
31 checkpoints opcionales en 30 lecciones.

## Reparto

Columnas: lecciones donde se añadió la sigla · otras lecciones donde ya salía (máx. 3) · tarjetas nuevas ·
si tiene checkpoint. «—/—» = solo en tarjetas, labs o práctica ya existentes.

| Sigla | Añadida en | Ya salía en | Tarjetas | Check |
|---|---|---|---|---|
| AAA | sp4m8 | sp1m1, sp1m2, sp1m7 | — |  |
| CHAP | sp3m5, sp4m2, sp4m8 | — | fcpa413 |  |
| ACL | — | sp1m1, sp2m5, sp2m8 | — |  |
| CIA | — | sp1m2, sp1m5, sp1m7 | — |  |
| AES | sp1m6, sp4m2 | sp2m5, sp4m8, sp5m1 | fcpa402 | sí |
| CIO | sp5m2 | — | — | sí |
| AES-256 | sp1m6 | sp2m5, sp5m1 | — | sí |
| CIRT | sp4m10 | — | fcpa419 |  |
| AH | — | sp3m5 | — |  |
| CMS | sp2m4 | — | — |  |
| AI | sp4m6 | — | — |  |
| COOP | sp3m7 | — | — |  |
| AIS | sp4m4 | — | fcpa405 |  |
| COPE | — | sp4m1, sp4m2 | — |  |
| ALE | sp5m4 | sp5m2, sp5m3 | fcpa503 | sí |
| CP | sp3m7 | — | — |  |
| AP | — | sp2m7 | — |  |
| CRC | sp1m6 | — | fcpa103 | sí |
| API | sp1m6, sp2m7, sp4m9 | sp1m2, sp1m4, sp1m5 | — | sí |
| CRL | — | sp1m7 | — |  |
| APT | — | sp2m1 | — |  |
| CSO | sp5m2 | — | — |  |
| ARO | — | sp5m2, sp5m3, sp5m4 | — |  |
| CSP | — | sp2m4 | — |  |
| ARP | sp2m7 | — | fcpa208 |  |
| CSR | sp1m7 | — | fcpa108 | sí |
| ASLR | — | sp2m7 | — |  |
| CSRF | sp2m7 | sp4m2 | fcpa207 |  |
| ATT&CK | sp4m10 | — | fcpa417 |  |
| CSU | sp3m5 | — | — |  |
| CTM | sp1m6 | — | — |  |
| AUP | — | sp1m1, sp1m2, sp5m1 | — |  |
| CTO | sp5m2 | — | — | sí |
| AV | — | sp4m5, sp5m3 | — |  |
| CVE | — | sp2m8, sp4m4, sp4m5 | — |  |
| BASH | sp4m9 | — | — |  |
| CVSS | — | sp4m4, sp4m5, sp5m4 | — |  |
| BCP | sp3m7 | — | fcpa308 |  |
| CYOD | — | sp4m1, sp4m2 | — |  |
| BGP | sp3m4 | — | — |  |
| DAC | — | sp4m7, sp4m8 | — |  |
| BIA | — | sp5m4 | — |  |
| DBA | — | sp1m6 | — |  |
| BIOS | — | sp1m6, sp2m4, sp2m6 | — |  |
| DDoS | sp4m7 | sp1m2, sp2m1, sp2m7 | fcpa408 | sí |
| BPA | — | sp5m4, sp5m5 | — |  |
| DEP | — | sp2m7 | — |  |
| BPDU | sp3m4 | — | fcpa303 | sí |
| DES | — | sp2m5 | — |  |
| BYOD | sp4m1 | sp4m2 | — |  |
| DHCP | — | sp3m5, sp4m11 | — |  |
| CA | sp1m7 | — | — |  |
| DHE | sp1m6 | — | fcpa104 |  |
| CAPTCHA | sp4m8 | — | — |  |
| DKIM | — | sp2m3, sp4m6, sp4m7 | — |  |
| DLL | — | sp2m4 | — |  |
| CAR | sp5m7 | — | fcpa506 |  |
| DLP | sp2m6 | sp1m2, sp3m5, sp3m6 | — | sí |
| CASB | — | sp3m5 | — |  |
| DMARC | sp4m7 | sp2m3, sp4m6 | — | sí |
| CBC | sp1m6, sp4m2 | — | fcpa101, fcpa402 | sí |
| CCMP | sp4m2 | — | fcpa402 | sí |
| DNAT | sp3m4 | — | fcpa304 | sí |
| CCTV | sp3m7 | sp1m1, sp1m4, sp2m7 | — | sí |
| DNS | sp4m7 | sp1m5, sp1m7, sp2m7 | fcpa411 | sí |
| CERT | sp4m10 | sp4m4 | — |  |
| DoS | — | — | — |  |
| CFB | sp1m6 | — | — |  |
| DPO | sp5m6 | — | fcpa505 | sí |
| DRP | sp3m7 | — | fcpa308 |  |
| IEEE | sp3m4 | — | — |  |
| DSA | sp1m6 | — | fcpa105 |  |
| DSL | sp3m5 | — | — |  |
| IKE | — | sp3m5 | — |  |
| EAP | sp4m2 | sp3m4, sp3m5 | — |  |
| IM | sp2m2 | — | fcpa201 |  |
| ECB | sp1m6 | — | fcpa101 | sí |
| IMAP | sp4m7 | — | fcpa410 |  |
| ECC | — | sp1m6, sp1m7 | — |  |
| IoC | sp2m6 | — | fcpa203 |  |
| ECDHE | sp1m6 | — | fcpa104 | sí |
| IoT | sp1m6, sp3m3, sp4m1 | sp3m2 | fcpa105 |  |
| ECDSA | sp1m6 | — | fcpa105 |  |
| IP | sp2m2, sp2m6, sp2m7, sp3m3, sp3m4, sp3m5, sp4m7 | sp1m1, sp1m5, sp2m1 | fcpa203, fcpa304 | sí |
| EDR | sp4m6, sp5m4 | sp1m1, sp1m3, sp1m5 | — |  |
| IPS | sp4m7 | sp1m1, sp2m7, sp3m3 | — |  |
| EFS | sp1m6, sp1m7 | — | — | sí |
| IPSec | sp3m4, sp3m5 | sp1m6, sp3m6 | fcpa305 | sí |
| ERP | — | sp1m3, sp1m5, sp3m1 | — |  |
| IR | — | sp1m4, sp4m11 | — |  |
| ESN | sp4m1 | — | — |  |
| IRC | sp2m6 | — | fcpa206 |  |
| ESP | sp3m5 | — | fcpa305 | sí |
| IRP | sp4m10 | — | fcpa419 |  |
| FACL | sp4m7 | — | — |  |
| ISO | — | sp1m2, sp5m5 | — |  |
| FDE | sp1m6 | sp1m7, sp3m6 | — |  |
| ISP | — | sp2m7 | — |  |
| FIM | sp4m7 | sp4m6 | — | sí |
| ISSO | sp5m2 | — | fcpa502 | sí |
| FPGA | sp3m3 | — | — |  |
| IV | sp1m6 | sp2m5 | fcpa101 |  |
| FRR | sp4m8 | — | fcpa416 |  |
| KDC | — | sp4m8 | — |  |
| FTP | sp4m1 | sp2m2, sp2m8, sp4m7 | — |  |
| KEK | sp1m7 | — | fcpa107 |  |
| FTPS | — | sp4m7 | — |  |
| L2TP | sp3m5 | — | fcpa305 | sí |
| GCM | sp1m6 | — | fcpa101 | sí |
| LAN | sp3m4 | sp1m3, sp2m2, sp2m7 | — |  |
| GDPR | sp3m6, sp5m6 | — | — |  |
| LDAP | sp4m8 | sp2m7, sp4m7 | — | sí |
| GPG | sp1m7 | sp1m6 | — |  |
| LEAP | sp4m2 | — | — |  |
| GPO | sp4m1, sp4m7 | — | fcpa409 | sí |
| GPS | sp4m8 | — | — |  |
| MaaS | sp5m5 | — | — |  |
| GPU | — | sp1m6 | — |  |
| MAC | sp2m7, sp4m2 | sp4m7, sp4m8 | fcpa208, fcpa402 | sí |
| GRE | sp3m4, sp3m5 | — | fcpa305 | sí |
| HA | — | sp3m3, sp3m7 | — |  |
| HDD | — | sp4m3 | — |  |
| MAN | sp3m4 | — | — |  |
| HIDS | — | sp2m8 | — |  |
| MBR | sp2m6 | — | fcpa205 | sí |
| HIPS | — | sp2m8 | — |  |
| MD5 | sp4m8 | sp1m6, sp2m5, sp2m7 | — |  |
| HMAC | sp1m6, sp2m7, sp4m7, sp4m8 | — | fcpa102, fcpa208, fcpa411 | sí |
| MDF | sp3m4 | — | fcpa312 |  |
| HOTP | sp4m8 | — | fcpa414 | sí |
| MDM | sp4m1 | sp2m5, sp2m8, sp4m2 | fcpa401 | sí |
| HSM | sp1m7 | sp2m5 | fcpa107 |  |
| MFA | sp3m5, sp4m8 | sp1m1, sp1m2, sp1m3 | — |  |
| HTML | sp2m4 | — | — |  |
| MFD | sp4m1 | — | — |  |
| HTTP | sp3m5 | sp2m2, sp2m7, sp4m1 | — |  |
| MFP | sp4m1 | — | — |  |
| HTTPS | sp3m5, sp4m4 | sp1m7, sp4m1, sp4m2 | fcpa405 | sí |
| ML | sp4m6 | — | — |  |
| HVAC | — | sp2m7 | — |  |
| MMS | sp2m2 | — | — |  |
| IaaS | sp3m1 | sp2m5 | — |  |
| MOA | — | sp5m4, sp5m5 | — |  |
| IaC | — | sp3m1, sp4m1, sp4m9 | — |  |
| MOU | — | sp5m4, sp5m5 | — |  |
| IAM | — | sp1m2, sp2m5, sp3m1 | — |  |
| MPLS | — | sp3m5 | — |  |
| ICMP | sp4m7 | — | — |  |
| MSA | — | sp5m4, sp5m5 | — |  |
| ICS | — | sp3m2, sp3m3, sp3m4 | — |  |
| MSCHAP | sp3m5, sp4m2, sp4m8 | — | fcpa413 |  |
| IDEA | sp1m6 | — | — |  |
| MSP | — | sp2m2, sp2m5 | — |  |
| IDF | sp3m4 | — | fcpa312 |  |
| MSSP | sp5m5 | — | fcpa504 | sí |
| IdP | — | sp4m8 | — |  |
| MTBF | sp3m7 | sp5m3, sp5m4 | fcpa309 |  |
| IDS | sp3m4, sp4m7 | sp1m1, sp2m8, sp3m5 | — |  |
| MTTF | sp3m7 | — | fcpa309 |  |
| MTTR | sp3m7 | sp5m3, sp5m4 | fcpa309 |  |
| PKI | sp1m7 | sp1m6, sp3m5, sp4m2 | fcpa112 |  |
| MTU | sp3m4, sp3m5 | — | — | sí |
| POP | sp4m7 | — | — |  |
| NAC | sp4m1 | sp4m6, sp4m7 | — | sí |
| POTS | sp3m5 | — | — | sí |
| NAT | sp3m4 | sp3m5 | — | sí |
| PPP | sp3m5 | — | — |  |
| NDA | — | sp5m4, sp5m5 | — |  |
| PPTP | sp3m5 | — | fcpa305 | sí |
| NFC | — | sp1m4 | — |  |
| PSK | — | sp4m2 | — |  |
| NGFW | — | sp3m4, sp3m5 | — |  |
| PTZ | sp1m4 | — | — |  |
| NIDS | sp4m7 | — | fcpa407 | sí |
| PUP | sp2m6 | — | fcpa204 | sí |
| NIPS | sp4m7 | — | fcpa407 | sí |
| RA | sp1m7 | — | — |  |
| NIST | sp1m6 | sp1m2, sp1m3 | — |  |
| NTFS | — | sp1m6 | — |  |
| RACE | sp1m6 | — | — |  |
| NTLM | — | sp2m7 | — |  |
| NTP | — | sp2m7, sp4m8, sp4m11 | — |  |
| RAD | sp5m1 | — | fcpa501 | sí |
| OAUTH | sp4m8 | — | — |  |
| RADIUS | sp3m5, sp4m8 | sp4m2 | fcpa412 | sí |
| OCSP | sp1m6 | sp1m7 | — | sí |
| RAID | sp3m7 | — | fcpa310 | sí |
| OID | sp1m7 | — | fcpa110 |  |
| RAS | sp3m5 | — | — |  |
| OS | sp2m4 | sp2m5, sp2m6, sp3m1 | fcpa205 |  |
| RAT | — | sp2m6 | — |  |
| OSINT | — | sp4m4 | — |  |
| RBAC | sp4m8 | — | — |  |
| OSPF | sp3m4 | — | — | sí |
| OT | — | sp2m8, sp3m3, sp3m4 | — |  |
| RC4 | sp4m2 | sp2m5, sp4m8 | fcpa402 | sí |
| OTA | sp4m1 | — | — |  |
| RDP | — | sp2m6, sp2m8 | — |  |
| OVAL | sp4m4 | — | fcpa406 | sí |
| RFID | — | sp1m4, sp2m7, sp3m3 | — |  |
| P12 | sp1m7 | — | fcpa109 |  |
| RIPEMD | sp1m6 | — | — |  |
| P2P | sp2m6 | — | fcpa206 |  |
| PaaS | — | sp2m5, sp3m1 | — |  |
| ROI | sp5m4 | — | fcpa503 | sí |
| PAC | sp3m4 | — | — | sí |
| RPO | — | sp3m7, sp5m3, sp5m4 | — |  |
| PAM | sp4m8 | sp4m9 | — |  |
| RSA | sp1m6, sp1m7 | sp2m5 | — | sí |
| RTBH | sp4m7 | — | fcpa408 | sí |
| PAP | sp4m8 | — | fcpa413 |  |
| RTO | sp4m8 | sp3m7, sp5m3, sp5m4 | — | sí |
| PAT | sp3m4 | — | fcpa304 | sí |
| RTOS | — | sp3m2, sp3m3, sp4m1 | — |  |
| PBKDF2 | — | sp1m6 | — |  |
| RTP | sp3m5 | — | fcpa306 | sí |
| PBX | sp3m5 | — | — | sí |
| S/MIME | — | sp2m3 | — |  |
| PCAP | sp4m11 | — | fcpa418 |  |
| PCI DSS | — | sp1m2, sp1m6, sp3m6 | — |  |
| SaaS | — | sp2m1, sp2m5, sp3m1 | — |  |
| SAE | sp4m2 | — | fcpa402 |  |
| PDU | sp3m7 | — | fcpa311 |  |
| SAML | — | sp4m8 | — |  |
| PEAP | sp4m2, sp4m8 | sp3m5 | fcpa413 |  |
| SAN | sp1m7 | — | — |  |
| PED | sp4m1 | — | — |  |
| SASE | — | sp3m4, sp3m5 | — |  |
| PEM | sp1m7 | — | fcpa109 | sí |
| SCADA | — | sp1m1, sp3m2, sp3m3 | — |  |
| PFS | sp1m6 | — | fcpa104 |  |
| SCAP | sp4m4 | sp4m1, sp4m6 | fcpa406 | sí |
| PGP | sp1m6, sp1m7 | — | fcpa112 |  |
| SCEP | sp1m7 | — | fcpa111 |  |
| PHI | sp3m6 | — | fcpa307 | sí |
| SD-WAN | sp3m5 | sp3m4 | — |  |
| PII | sp3m6 | — | fcpa307 | sí |
| SDK | sp4m2 | — | — |  |
| SDLC | sp5m1 | — | fcpa501 | sí |
| PIV | sp4m8 | — | fcpa415 | sí |
| SDLM | sp5m1 | — | fcpa501 | sí |
| PKCS | sp1m7 | — | fcpa108 | sí |
| SDN | — | sp3m1, sp3m2 | — |  |
| TOTP | sp4m8 | — | fcpa414 | sí |
| SE Linux | — | sp4m7, sp4m8 | — |  |
| TOU | — | sp2m4 | — |  |
| SED | sp1m6 | — | fcpa106 |  |
| TPM | — | sp1m7 | — |  |
| SEH | sp2m4 | — | fcpa202 | sí |
| TTP | — | sp1m4 | — |  |
| SFTP | — | sp3m4, sp3m6, sp4m7 | — |  |
| TSIG | sp4m7 | — | fcpa411 |  |
| SHA | sp1m6 | sp1m2, sp2m5, sp2m7 | — | sí |
| UAT | sp1m5 | — | fcpa113 |  |
| SHTTP | sp3m5 | — | — |  |
| UAV | sp1m4 | — | — |  |
| SIEM | sp4m6 | sp1m1, sp2m6, sp2m7 | — |  |
| UDP | sp3m5, sp4m8 | sp4m7 | fcpa412 | sí |
| SIM | — | sp4m8 | — |  |
| UEFI | — | sp2m4, sp2m6 | — |  |
| SLA | sp5m5 | sp4m5, sp5m4 | fcpa504 | sí |
| UEM | sp4m1 | — | fcpa401 | sí |
| SLE | — | sp5m2, sp5m3, sp5m4 | — |  |
| UPS | sp3m7 | sp2m7 | fcpa311 |  |
| SMS | sp2m2, sp4m8 | sp2m3 | fcpa201 | sí |
| URI | sp4m7 | — | — |  |
| SMTP | sp4m7 | sp1m5 | fcpa410 |  |
| URL | sp4m7 | sp2m3, sp2m4, sp2m7 | — |  |
| SMTPS | sp4m7 | — | fcpa410 |  |
| USB | sp4m1 | sp1m7, sp2m1, sp2m2 | — |  |
| SNMP | — | sp4m6 | — |  |
| USB OTG | sp4m1 | — | — |  |
| SOAP | sp4m9 | — | — |  |
| UTM | — | sp3m4, sp3m5 | — |  |
| SOAR | sp4m6, sp4m9 | — | — |  |
| UTP | sp3m4 | — | — |  |
| VBA | sp4m9 | — | — |  |
| SoC | sp3m3 | — | — |  |
| VDE | sp3m2 | — | — |  |
| SOC | sp5m5 | sp1m5, sp2m1, sp2m6 | fcpa504 |  |
| VDI | sp3m2 | — | fcpa302 | sí |
| SOW | — | sp5m4, sp5m5 | — |  |
| VLAN | sp3m4 | sp1m1, sp1m2, sp1m5 | — |  |
| SPF | — | sp2m3, sp4m6, sp4m7 | — |  |
| VLSM | sp3m4 | — | — | sí |
| SPIM | sp2m2 | — | fcpa201 | sí |
| VM | — | sp2m5, sp3m2, sp4m5 | — |  |
| SQL | sp2m4 | sp2m5, sp2m7, sp3m5 | — | sí |
| VoIP | sp2m2, sp3m5 | — | fcpa201, fcpa306 |  |
| SQLi | sp2m4 | sp3m5 | — |  |
| VPC | sp3m1 | — | fcpa301 |  |
| SRTP | sp3m5 | — | fcpa306 | sí |
| VPN | sp3m2, sp3m5, sp4m8 | sp1m2, sp1m3, sp1m5 | — | sí |
| SSD | — | sp4m3, sp4m11 | — |  |
| VTC | sp3m5 | — | — |  |
| SSH | sp4m8 | sp3m6, sp4m1, sp4m7 | — |  |
| WAF | sp3m4 | sp2m4, sp3m5, sp4m5 | — |  |
| SSL | — | sp1m5 | — |  |
| WAP | sp4m2 | — | — |  |
| SSO | — | sp1m5, sp4m7, sp4m8 | — |  |
| WEP | sp4m2 | sp2m2 | — |  |
| STIX | sp4m4 | — | fcpa405 | sí |
| WIDS | — | sp2m7 | — |  |
| SWG | — | sp3m5 | — |  |
| WIPS | — | sp2m7 | — |  |
| TACACS+ | sp4m8 | — | fcpa412 | sí |
| WO | — | sp5m5 | — |  |
| WPA | sp4m2 | — | fcpa402 | sí |
| TAXII | sp4m4 | — | fcpa405 | sí |
| WPS | sp4m2 | — | fcpa403 | sí |
| WTLS | sp4m2 | — | — |  |
| TCP/IP | sp3m4 | — | — |  |
| XDR | — | sp4m6, sp4m7 | — |  |
| XML | sp4m4, sp4m9 | sp4m8 | fcpa406 |  |
| TGT | — | sp4m8 | — |  |
| XOR | sp1m6 | — | — |  |
| TKIP | sp4m2 | — | fcpa402 | sí |
| XSRF | sp2m7 | — | fcpa207 |  |
| TLS | sp1m6, sp1m7, sp3m5, sp4m2, sp4m7, sp4m8 | sp1m5, sp2m5, sp2m7 | fcpa110, fcpa413 | sí |
| XSS | sp2m4, sp4m2 | sp3m5 | — |  |
| TOC | — | sp2m4 | — |  |
| OWASP | sp4m2 | — | fcpa404 |  |
