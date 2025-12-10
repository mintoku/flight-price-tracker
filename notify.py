from discord import SyncWebhook
from config import DISCORD_WEBHOOK_URL

webhook = SyncWebhook.from_url(DISCORD_WEBHOOK_URL)

def notify(message):
    webhook.send(message)
