# services.py
from abc import ABC, abstractmethod
import logging
from models import Product, CartItem  # Wajib diimpor dari models.py
from typing import List

LOGGER = logging.getLogger('SERVICES')

# --- INTERFACE PEMBAYARAN (Diperlukan untuk DIP/OCP) ---
class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: float) -> bool:
        pass

# --- IMPLEMENTASI PEMBAYARAN TUNAI ---
class CashPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"Menerima TUNAI sejumlah: Rp{amount:,.0f}")
        return True

#--- IMPLEMENTASI PEMBAYARAN KARTU DEBIT ---
class DebitCardPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        # Simulasi logika otentikasi/verifikasi kartu debit
        LOGGER.info(f"Memproses Kartu Debit sejumlah: Rp{amount:,.0f}")
        # Anggap sukses jika jumlah > 0
        if amount > 0:
            LOGGER.info("Pembayaran Kartu Debit berhasil diproses.")
            return True
        else:
            LOGGER.error("Gagal memproses Kartu Debit.")
            return False
        
# --- SERVICE KERANJANG BELANJA (Logika Inti Bisnis) ---
class ShoppingCart:
    """Mengelola item, kuantitas, dan total harga pesanan (SRP)."""
    def __init__(self):
        self._items: dict[str, CartItem] = {}

    def add_item(self, product: Product, quantity: int = 1):
        if product.id in self._items:
            self._items[product.id].quantity += quantity
        else:
            self._items[product.id] = CartItem(product=product, quantity=quantity)
        LOGGER.info(f"Added {quantity}x {product.name} to cart.")

    def get_items(self) -> List[CartItem]:
        return list(self._items.values())

    @property
    def total_price(self) -> float:
        return sum(item.subtotal for item in self._items.values())
