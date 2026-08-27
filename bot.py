#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Last War Survival Game - Otomatik Bot
Altın Toplama, Zombi Katılma, Savaşa Otomatik Katılma
"""

import pyautogui
import schedule
import time
import json
import logging
from datetime import datetime
from PIL import ImageGrab

# Logging ayarı
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# PyAutoGUI güvenliği
pyautogui.FAILSAFE = True

class LastWarBot:
    def __init__(self, config_file='config.json'):
        """Bot'u başlat ve ayarları yükle"""
        self.config = self.load_config(config_file)
        self.is_running = False
        self.battle_count = 0
        self.gold_collected = 0
        logger.info("🤖 Last War Bot başlatıldı!")
        
    def load_config(self, config_file):
        """config.json dosyasını yükle"""
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.error(f"❌ {config_file} bulunamadı!")
            return {}
    
    def screenshot(self):
        """Ekran görüntüsü al"""
        try:
            screenshot = ImageGrab.grab()
            return screenshot
        except Exception as e:
            logger.error(f"❌ Ekran görüntüsü alınamadı: {e}")
            return None
    
    def click(self, x, y, delay=0.5):
        """Fare tıklaması yap"""
        try:
            pyautogui.click(x, y)
            time.sleep(delay)
            logger.info(f"✅ Tıklama: ({x}, {y})")
        except Exception as e:
            logger.error(f"❌ Tıklama başarısız: {e}")
    
    def move_mouse(self, x, y):
        """Fareyi hareket ettir"""
        try:
            pyautogui.moveTo(x, y, duration=0.3)
        except Exception as e:
            logger.error(f"❌ Fare hareketi başarısız: {e}")
    
    # 🎯 SAVAŞA KATIL
    def auto_join_battle(self):
        """Otomatik savaşa katıl"""
        logger.info("⚔️ Savaşa katılmaya hazırlanılıyor...")
        
        try:
            # Savaş butonunu bul ve tıkla
            battle_coords = self.config['coordinates']['battle_button']
            self.click(battle_coords[0], battle_coords[1], delay=2)
            
            # Onay butonunu tıkla
            confirm_coords = self.config['coordinates']['confirm_button']
            time.sleep(1)
            self.click(confirm_coords[0], confirm_coords[1], delay=1)
            
            self.battle_count += 1
            logger.info(f"✅ Savaşa katıldı! (Toplam: {self.battle_count})")
            
        except Exception as e:
            logger.error(f"❌ Savaşa katılma başarısız: {e}")
    
    # 💰 ALTIN TOPLA
    def farm_gold(self):
        """Otomatik altın toplama"""
        logger.info("💰 Altın toplanıyor...")
        
        try:
            # Altın toplama butonuna tıkla
            gold_coords = self.config['coordinates']['gold_collect']
            self.click(gold_coords[0], gold_coords[1], delay=1)
            
            # Birden fazla kez tıkla (oto-farm)
            for i in range(3):
                time.sleep(0.5)
                self.click(gold_coords[0], gold_coords[1], delay=0.5)
            
            self.gold_collected += self.config['targets']['gold_amount']
            logger.info(f"✅ Altın toplandı! (Toplam: {self.gold_collected})")
            
        except Exception as e:
            logger.error(f"❌ Altın toplama başarısız: {e}")
    
    # 🧟 ZOMBİ KATILMA
    def kill_zombies(self):
        """Otomatik zombi katılma"""
        logger.info("🧟 Zombilere saldırılıyor...")
        
        try:
            target_coords = self.config['coordinates']['zombie_target']
            
            # Zombi hedefine tıkla
            self.click(target_coords[0], target_coords[1], delay=1)
            
            # Saldırıyı onayla
            time.sleep(1)
            confirm_coords = self.config['coordinates']['confirm_button']
            self.click(confirm_coords[0], confirm_coords[1], delay=2)
            
            logger.info(f"✅ Zombi katılması tamamlandı!")
            
        except Exception as e:
            logger.error(f"❌ Zombi katılması başarısız: {e}")
    
    # 📅 ZAMANLANMIŞ GÖREVLER
    def schedule_tasks(self):
        """Zamanlanmış görevleri ayarla"""
        config = self.config['schedules']
        
        # Savaşa Katılma Saatleri
        if config['auto_join_battles']['enabled']:
            for battle_time in config['auto_join_battles']['times']:
                schedule.every().day.at(battle_time).do(self.auto_join_battle)
                logger.info(f"📅 Savaşa katılma planlandı: {battle_time}")
        
        # Altın Toplama Saatleri
        if config['farm_gold']['enabled']:
            for gold_time in config['farm_gold']['times']:
                schedule.every().day.at(gold_time).do(self.farm_gold)
                logger.info(f"📅 Altın toplama planlandı: {gold_time}")
        
        # Zombi Katılma Saatleri
        if config['kill_zombies']['enabled']:
            for zombie_time in config['kill_zombies']['times']:
                schedule.every().day.at(zombie_time).do(self.kill_zombies)
                logger.info(f"📅 Zombi katılması planlandı: {zombie_time}")
    
    # 🎮 BOT ÇALIŞT
    def run(self):
        """Bot'u çalıştır"""
        self.is_running = True
        self.schedule_tasks()
        
        logger.info("🚀 Bot çalışmaya başladı!")
        logger.info("⏹️  Durdurmak için Ctrl+C tuşuna basın")
        
        try:
            while self.is_running:
                schedule.run_pending()
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("\n✋ Bot durduruldu!")
            self.is_running = False
    
    # 📊 İSTATİSTİK GÖR
    def show_stats(self):
        """Bot istatistiklerini göster"""
        print("\n" + "="*50)
        print("📊 LAST WAR BOT - İSTATİSTİKLER")
        print("="*50)
        print(f"⚔️  Toplam Savaş: {self.battle_count}")
        print(f"💰 Toplam Altın: {self.gold_collected}")
        print(f"🕐 Çalışma Saati: {datetime.now().strftime('%H:%M:%S')}")
        print("="*50 + "\n")

def main():
    """Ana fonksiyon"""
    print("""
    ╔══════════════════════════════════════╗
    ║   🎮 LAST WAR BOT - Başlatılıyor    ║
    ║   Otomatik Altın/Zombi/Savaş       ║
    ╚══════════════════════════════════════╝
    """)
    
    # Bot'u oluştur
    bot = LastWarBot(config_file='config.json')
    
    # Ayarları göster
    logger.info("⚙️  Ayarlar yüklendi:")
    logger.info(f"  - Savaş Saatleri: {bot.config['schedules']['auto_join_battles']['times']}")
    logger.info(f"  - Altın Saatleri: {bot.config['schedules']['farm_gold']['times']}")
    logger.info(f"  - Zombi Saatleri: {bot.config['schedules']['kill_zombies']['times']}")
    
    # Bot'u çalıştır
    bot.run()

if __name__ == "__main__":
    main()
