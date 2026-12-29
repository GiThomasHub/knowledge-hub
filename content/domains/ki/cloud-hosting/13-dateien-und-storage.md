---
title: Dateien speichern – Storage, Zugriffsregeln und die Lücke im Backup
level: L2
summary: Warum Dateien in einen Objektspeicher gehören, wie öffentliche und private Ablagen funktionieren, wie du Uploads prüfst, was es kostet und warum das Datenbank-Backup deine Dateien nicht enthält.
competencies: [ki-cld-13]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://supabase.com/docs/guides/storage/security/access-control (Policies, öffentliche und signierte Adressen, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/storage/uploads/faq (signierte Adressen und Widerruf, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/storage/uploads/resumable-uploads (fortsetzbare Uploads ab 6 MB)
  - https://supabase.com/docs/guides/platform/backups (Dateien nicht im Backup, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/storage/management/download-objects (Dateien über die S3-kompatible Schnittstelle herunterladen, geprüft 29.12.2026)
  - https://supabase.com/pricing.md (Speicher, Dateigrösse, Datenverkehr, geprüft 29.12.2026)
  - https://developers.cloudflare.com/r2/pricing/ (Preise R2, geprüft 29.12.2026)
  - https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html (Uploads prüfen)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Objektspeicher für Web-Apps: Supabase Storage Buckets public und private, Policies auf storage.objects, signierte URLs, Standard- und resumable Upload, Uploads prüfen nach OWASP, Backups enthalten keine Dateien, Preise Supabase und Cloudflare R2, Kosten in CHF; Windows"
---

:::tldr
Dateien gehören in einen **[[Objektspeicher]]**, die Datenbank merkt sich nur den Pfad. Alles **privat**, ausser es soll wirklich jeder sehen. Prüfe jeden Upload. Und: Das Datenbank-Backup von Supabase enthält **die Dateien nicht**.
:::

## Warum nicht in die Datenbank

Grosse Dateien blähen die Datenbank auf, verteuern sie und machen Backups langsam. Ein Objektspeicher ist dafür gebaut und günstiger.

| In die Datenbank | In den Objektspeicher |
|---|---|
| Name, Grösse, Besitzer, Pfad | das Bild, das PDF, das Video |

:::bildlich Garderobe mit Nummern
Die Datenbank ist das Büchlein «Nummer 47 gehört Frau Keller». Der Mantel hängt im Raum daneben. Das Büchlein zu kopieren, sichert keinen Mantel.
:::

## Öffentlich oder privat

| | Öffentlicher Bucket | Privater Bucket |
|---|---|---|
| Lesen | wer die Adresse kennt | nur mit Berechtigung oder signierter Adresse |
| Für | Logo, Produktbilder | Verträge, Rechnungen, Fotos von Personen |

Bei Supabase regeln **Policies auf `storage.objects`** Hochladen, Auflisten, Ändern und Löschen. Ausnahme: Das Herunterladen über die öffentliche Adresse eines öffentlichen Buckets und Zugriffe über signierte Adressen werden **nicht** erneut gegen die Policies geprüft.

```sql
create policy "eigene dateien lesen"
on storage.objects for select to authenticated
using (
  bucket_id = 'belege'
  and (storage.foldername(name))[1] = (select auth.uid())::text
);

create policy "eigene dateien hochladen"
on storage.objects for insert to authenticated
with check (
  bucket_id = 'belege'
  and (storage.foldername(name))[1] = (select auth.uid())::text
);
```

Jede Person hat so ihren Ordner, benannt nach ihrer ID.

## Signierte Adressen

```javascript
const { data } = await supabase.storage
  .from('belege').createSignedUrl(pfad, 60)   // 60 Sekunden
```

:::falle Die Adresse ist der Schlüssel
Wer eine signierte Adresse hat, kommt an die Datei – auch ohne Anmeldung. Eine **einzelne** Adresse lässt sich nicht widerrufen. Halte die Gültigkeit kurz und schreib solche Adressen nicht in Logs oder Mails mit langer Frist.
:::

## Uploads prüfen

- **Erlaubte Typen** als Liste, nicht Verbotsliste; Inhalt prüfen, nicht nur Endung.
- **Grösse begrenzen**, auch in den Bucket-Einstellungen.
- **Neuen Dateinamen** erzeugen (z. B. eine zufällige ID); den Originalnamen als Daten speichern.
- Hochgeladenes nie als Programm ausführen; bei fremden Dateien Virenprüfung erwägen.

:::gem Fotos verraten den Wohnort
Handyfotos enthalten oft Aufnahmeort und Zeitpunkt (EXIF-Daten). Wenn Fotos öffentlich werden, entferne diese Angaben beim Verarbeiten.
:::

Für grosse Dateien (ab etwa 6 MB) oder wackliges Netz empfiehlt Supabase den **fortsetzbaren** Upload.

## Kosten (Stand 29.12.2026)

| | Supabase Free | Supabase Pro | Cloudflare R2 |
|---|---|---|---|
| Speicher inklusive | 1 GB | 100 GB | 10 GB |
| Darüber je GB und Monat | – | USD 0.0213 | USD 0.015 |
| Datenverkehr hinaus | 5 GB | 250 GB, dann USD 0.09 je GB | kostenlos |
| Grösste Datei | 50 MB | bis 500 GB | siehe Anbieter |

R2 verrechnet zusätzlich Zugriffe (Lesen und Schreiben) über die Gratismenge hinaus. Bei viel Auslieferung, etwa Videos, zählt der **Datenverkehr** mehr als der Speicher.

## Die Lücke im Backup

:::falle Wiederhergestellt, aber alle Bilder fehlen
Backups der Supabase-Datenbank enthalten nur die **Angaben über** die Dateien, nicht die Dateien selbst. Gelöschte Dateien bringt auch eine Wiederherstellung nicht zurück.
:::

Sichere die Dateien **separat**, etwa mit einem geplanten Abgleich über die S3-kompatible Schnittstelle in einen zweiten Speicher – und teste, ob du eine Datei zurückholen kannst.

:::berater
Frag nach Menge und Art: «Wie viele Dateien, wie gross, wer darf sie sehen, wie lange bleiben sie?» Daraus folgen Speicherwahl, Kosten, Löschkonzept und Sicherung in einem Gespräch.
:::

:::spickzettel
- Datei in den Speicher, Pfad in die Datenbank
- Standard **privat**; Policies auf `storage.objects`
- Signierte Adressen kurz halten
- Typ, Grösse, Name prüfen
- **Dateien separat sichern**
:::

:::selbstcheck 3
:::
