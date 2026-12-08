# news-4-me

Populate the `API_KEY` env var and run `app.py`. 

Open `localhost:5000` and you're good to go. 

# Compose

- `docker compose up -d --build`
- `docker compose down` or append `-v` to delete volumes


# TODO

- dockerize the solution
- run goatcounter as a container, connect the app + analytics networks
- find a means to restrict access to the site, maybe Firebase, something else?

## Backups

```
docker run --rm \
  -v news-4-me_goatcounter-data:/data:ro \
  -v "$(pwd)/backups:/backup" \
  alpine \
  tar czf /backup/goatcounter-backup.tar.gz -C /data .
```