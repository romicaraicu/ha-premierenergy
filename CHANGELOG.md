# Istoric versiuni

Versiunile urmează [SemVer](https://semver.org/lang/ro/):
- **0.x.0**: funcții noi (senzori, carduri, acțiuni)
- **0.x.y**: reparații și documentație

Pașii de actualizare sunt în [docs/actualizare.md](docs/actualizare.md).

---

## 0.3.0 · 2026-12-07

**Nou**
- Senzor **Index contor** (`sensor.premierenergy_<pod>_index_contor`): ultimul index transmis. Atributele `lunar` (indexul din fiecare lună), `anual` (index de început/sfârșit și consum pe an) și `istoric` (toate citirile, inclusiv cele respinse).
- Dashboard: secțiune nouă **Index contor**, cu un tabel pe fiecare an: lună, dată, index, consum.
- Card opțional `dashboard/card_grafic_index_apexcharts.yaml`: evoluția indexului pe 3 ani și consumul lunar, anul acesta comparat cu anul trecut.
- `tools/genereaza_dashboard.py` generează acum toate cardurile (3 fișiere).
- `index_transmis` (la *Perioadă transmitere index*) se deduce și din istoricul citirilor, când portalul nu îl raportează.

**De știut**
- Premier Energy păstrează doar autocitirile tale; lunile citite de distribuitor nu apar.

**De făcut după actualizare**
- Regenerează dashboard-ul și lipește-l din nou, apoi adaugă cardul cu graficele de index (vezi [ghidul de actualizare](https://github.com/romicaraicu/ha-premierenergy/blob/main/docs/actualizare.md#2-actualizează-dashboard-ul)).

## 0.2.0 · 2026-11-25

**Nou**
- Senzor **Plătit în anul curent** (`sensor.premierenergy_<pod>_cost_an_curent`). Atributul `cost_anual` conține, pentru fiecare an: suma plătită, suma facturată, restul de plată, numărul de facturi, kWh consumați și prețul mediu pe kWh.
- Dashboard: secțiune nouă **Cost pe ani**, cu tabel și bare.

**De făcut după actualizare**
- Ca să apară secțiunea nouă, regenerează dashboard-ul și lipește-l din nou (vezi [ghidul de actualizare](https://github.com/romicaraicu/ha-premierenergy/blob/main/docs/actualizare.md#2-actualizează-dashboard-ul)).

## 0.1.1 · 2026-11-24

- Documentație rescrisă: README nou și ghiduri în `docs/`
- Instalare prin Marketplace (Home Assistant 2026.11+)
- `.gitignore` exclude dashboard-urile generate (conțin POD-ul)

## 0.1.0 · 2026-11-24

Prima versiune:
- login cu email și parolă
- locuri de consum, consum lunar, facturi de plată și plătite, plăți
- perioada de transmitere a indexului
- acțiunea `premierenergy.trimite_index`
- dashboard
