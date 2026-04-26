from django.db import models
from django.conf import settings
from cryptography.fernet import Fernet

class PaymentRecord(models.Model):
    user = models.CharField(max_length=50)
    card_number = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        cipher = Fernet(settings.FERNET_KEY.encode())
        
        if not self.card_number.startswith('gAAAAA'): 
            encrypted_bytes = cipher.encrypt(self.card_number.encode())
            self.card_number = encrypted_bytes.decode()
            
        super().save(*args, **kwargs)

    def get_decrypted_card(self):
        cipher = Fernet(settings.FERNET_KEY.encode())
        try:
            return cipher.decrypt(self.card_number.encode()).decode()
        except Exception:
            return "Invalid Encrypted Payload"