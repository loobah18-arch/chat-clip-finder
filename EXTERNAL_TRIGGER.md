# Reliable trigger (cron-job.org)

GitHub skips most `schedule` ticks on busy runners (in December 2026 the
every-10-minute cron really fired about twice a day), so uploads landed hours
late. An external trigger fixes that. Each tick is cheap: it exits in seconds
unless the next upload is less than 90 minutes away.

1. GitHub → Settings → Developer settings → Fine-grained tokens → new token.
   Repository access: only `chat-clip-finder`. Permission: **Actions: Read and write**.
2. cron-job.org → Create cronjob
   - URL: `https://api.github.com/repos/loobah18-arch/chat-clip-finder/actions/workflows/auto_clip.yml/dispatches`
   - Schedule: every 15 minutes
   - Advanced → Request method: **POST**
   - Headers:
     - `Authorization: Bearer <your token>`
     - `Accept: application/vnd.github+json`
     - `Content-Type: application/json`
   - Body: `{"ref":"main","inputs":{"slot_run":"true"}}`
3. Delete any older cron-job.org job (for example an 8:30 one) that dispatches
   this workflow with other inputs. A `slot_run` tick behaves exactly like a
   scheduled tick: due-time check, safety layers, slot wait.
