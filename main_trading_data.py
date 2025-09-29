import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
from rich.console import Console
from rich.table import Table
from rich import box

# Load env.file
load_dotenv()

# Fungsinya untuk bikin object console yang bisa dipakai untuk print teks dengan warna
console = Console()

# === KONEKSI DATABASE ===
def buat_koneksi():
    """Membuat koneksi ke database MySQL menggunakan SQLAlchemy"""
    try:
        user = os.getenv('DB_USER')
        password = os.getenv('DB_PASSWORD') 
        host = 'localhost'
        db_name = 'trading_data'

        # Format connection string: mysql+driver://username:password@host/database
        engine = create_engine(f'mysql+mysqlconnector://{user}:{password}@{host}/{db_name}')
        print(" Koneksi ke database berhasil")
        return engine
    except Exception as e:
        print(f"Terjadi error: '{e}'")
        return None


# === AMBIL DATA === 
def ambil_data(engine):
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM trading_log"))
        return [dict(row._mapping) for row in result]


# === BUAT TABEL DENGAN RICH TABLE ===
def tampilkan_table(data):
    table = Table(title="Trading Logs", box=box.SQUARE, show_lines=True)

    # Tambah header kolom
    if data:
        for col in data[0].keys():
            table.add_column(col, style="green", no_wrap=False)

    # Tambah semua baris (tanpa pagination)
    for row in data:
        table.add_row(*[str(value) for value in row.values()])

    return table


# # === READ TABLE USING RICH TABLE ===
def read_table(engine):
    data = ambil_data(engine)
    console.print(tampilkan_table(data))


# === TAMBAH DATA TRADING ===
def tambah_data(engine):
    pair = input("Masukkan Pair: ")
    direction = input("Masukkan Arah (BUY/SELL): ")
    entry = float(input("Masukkan Entry Price: "))
    exit_price = float(input("Masukkan Exit Price: "))
    sl = float(input("Masukkan Stop Loss: "))
    tp = float(input("Masukkan Take Profit: "))
    lotsize = float(input("Masukkan Lotsize: "))
    leverage = int(input("Masukkan Leverage: "))
    rr = float(input("Masukkan Risk Reward: "))
    pips = float(input("Masukkan Jumlah Pips: "))
    profit_loss = float(input("Masukkan Profit/Loss: "))
    status = input("Masukkan Status (WIN/LOSS/BEP): ")
    bias = input("Masukkan Bias: ")
    date_open = input("Tanggal Open (YYYY-MM-DD HH:MM:SS): ")
    date_close = input("Tanggal Close (YYYY-MM-DD HH:MM:SS): ")

    query = text("""
        INSERT INTO trading_log (
            pair, direction, entry_price, exit_price, stop_loss, take_profit, 
            lotsize, leverage, risk_reward, pips, profit_loss, status, bias, date_open, date_close
        ) VALUES (
            :pair, :direction, :entry_price, :exit_price, :stop_loss, :take_profit, 
            :lotsize, :leverage, :risk_reward, :pips, :profit_loss, :status, :bias, :date_open, :date_close
        )
    """)

    with engine.begin() as conn:
        conn.execute(query, {
            "pair": pair, "direction": direction, "entry_price": entry, "exit_price": exit_price,
            "stop_loss": sl, "take_profit": tp, "lotsize": lotsize, "leverage": leverage,
            "risk_reward": rr, "pips": pips, "profit_loss": profit_loss,
            "status": status, "bias": bias, "date_open": date_open, "date_close": date_close
        })
    print(" Data Trading berhasil ditambahkan!")


# === STATISTIK WINRATE ===
def tampilkan_winrate(engine):
    df = pd.read_sql("SELECT status FROM trading_log", engine)
    winrate = (df["status"].str.upper() == "WIN").mean() * 100
    print(f"\n Winrate Anda: {winrate:.2f}%")

# === VISUALISASI PAIR PAKAI STACKED BAR CHART ===
def visualisasi_pair_stacked(engine):
    # Ambil data
    df = pd.read_sql("SELECT pair, status FROM trading_log", engine)
    win_data = df.groupby(["pair", "status"]).size().unstack(fill_value=0)

    colors = {"WIN": "green", "LOSS": "red", "BEP": "gray"}

    ax = win_data.plot(
        kind="bar",
        stacked=True,
        figsize=(10,6),
        color=[colors.get(col, "blue") for col in win_data.columns]
    )

    for container in ax.containers:
        ax.bar_label(container, label_type="center", fontsize=9, color="white")

    # Judul & label
    plt.title(" Distribusi Hasil Trading per Pair ", fontsize=14, fontweight="bold")
    plt.xlabel("Pair", fontsize=12)
    plt.ylabel("Jumlah Trading", fontsize=12)

    plt.legend(title="Status", fontsize=10)
    plt.tight_layout()
    plt.show()


# === RATA-RATA PROFIT ===
def rata_rata_profit(engine):
    df = pd.read_sql("SELECT profit_loss FROM trading_log WHERE profit_loss > 0", engine)
    if len(df) > 0:
        print(f"\n Rata-rata Profit: {df['profit_loss'].mean():.2f}")
    else:
        print("\n Belum ada data profit.")


# === RATA-RATA LOSS ===
def rata_rata_loss(engine):
    df = pd.read_sql("SELECT profit_loss FROM trading_log WHERE profit_loss < 0", engine)
    if len(df) > 0:
        print(f"\n Rata-rata Loss: {df['profit_loss'].mean():.2f}")
    else:
        print("\n Belum ada data loss.")

def hapus_data(engine, id):
    """Menghapus data berdasarkan id"""
    try:
        konfirmasi = input('Apakah kamu yakin ingin mengapus data ini (yes/no)?: ')
        if konfirmasi != 'yes':
            print('Hapus data dibatalkan')
            return
        
        with engine.begin() as conn:  # pakai begin biar auto commit
            conn.execute(text("DELETE FROM trading_log WHERE id = :id"), {"id": id})
        print(f" Data dengan ID {id} berhasil dihapus.")

    except Exception as e:
        print(f" Gagal menghapus data: {e}")


def visualisasi_histogram(engine):
    # Daftar kolom numerik yang bisa dipilih
    kolom_numerik = ["profit_loss", "pips", "risk_reward"]

    while True:
        print("\n=== Pilih Kolom Numerik ===")
        for i, kolom in enumerate(kolom_numerik, start=1):
            print(f"{i}. {kolom}")
        print(f"{len(kolom_numerik) + 1}. Kembali ke menu utama")

        pilihan = input("Masukkan nomor kolom: ").strip()

        try:
            pilihan = int(pilihan)
        except ValueError:
            print("Input harus berupa angka. Coba lagi.")
            continue

        if pilihan == len(kolom_numerik) + 1:
            print("Kembali ke menu utama...")
            return

        if pilihan < 1 or pilihan > len(kolom_numerik):
            print("Pilihan tidak valid. Coba lagi.")
            continue

        kolom = kolom_numerik[pilihan - 1]
        df = pd.read_sql(f"SELECT {kolom} FROM trading_log", engine)
        series = df[kolom].dropna()

        if series.empty:
            print(f"Tidak ada data valid untuk kolom '{kolom}'. Pilih kolom lain.")
            continue

        # === Histogram ===
        plt.figure(figsize=(8,5))
        plt.hist(series, bins=10, color="skyblue", edgecolor="black")
        plt.title(f"Distribusi {kolom}")
        plt.xlabel(kolom)
        plt.ylabel("Frekuensi")
        plt.show(block=True)  # block=True biar selesai dulu baru lanjut

        # === Statistik Deskriptif ===
        mean_val = series.mean()
        median_val = series.median()
        q1 = series.quantile(0.25)
        q2 = series.quantile(0.50)  # sama dengan median
        q3 = series.quantile(0.75)

        print(f"\nStatistik {kolom}:")
        print(f"Mean   : {mean_val:.2f}")
        print(f"Median : {median_val:.2f}")
        print(f"Q1 (25%): {q1:.2f}")
        print(f"Q2 (50%): {q2:.2f}")
        print(f"Q3 (75%): {q3:.2f}")

        # === Sub-menu setelah tampil hasil ===
        while True:
            print("\n=== Apa yang ingin Anda lakukan selanjutnya? ===")
            print("1. Pilih kolom lain")
            print("2. Kembali ke menu utama")
            lanjut = input("Pilih (1/2): ")

            if lanjut == "1":
                break  # ulangi while utama
            elif lanjut == "2":
                print("Kembali ke menu utama...")
                return
            else:
                print("Pilihan tidak valid. Coba lagi.")



# === MAIN MENU ===
def main_menu(engine):
    while True:
        print("\n=== MENU TRADING APP ===")
        print("1. Lihat Data Trading")
        print("2. Tambah Data Trading")
        print("3. Tampilkan Statistik Winrate")
        print("4. Tampilkan Visualisasi Pair & Tingkat Kemenangan")
        print("5. Tampilkan Rata-Rata Profit")
        print("6. Tampilkan Rata-Rata Loss")
        print("7. Tampilkan Histogram Kolom Numerik")
        print("8. Hapus Data Trading")
        print("9. Keluar")

        pilihan = input('Pilih menu (1-9): ')

        if pilihan == "1":
            data = ambil_data(engine)
            console.print(tampilkan_table(data))
        elif pilihan == "2":
            tambah_data(engine)
        elif pilihan == "3":
            tampilkan_winrate(engine)
        elif pilihan == "4":
            visualisasi_pair_stacked(engine)
        elif pilihan == "5":
            rata_rata_profit(engine)
        elif pilihan == "6":
            rata_rata_loss(engine)
        elif pilihan == "7":
            visualisasi_histogram(engine)
        elif pilihan == "8":
            trade_id = input('Masukan ID trading yang mau dihapus: ')
            hapus_data(engine, trade_id)
        elif pilihan == "9":
            print('Keluar dari aplikasi.')
            break
        else:
            print('Pilihan tidak valid, coba lagi.')


# === JALANKAN PROGRAM ===
if __name__ == "__main__":
    engine = buat_koneksi()
    if engine:
        main_menu(engine)
