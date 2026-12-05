"""Carian setup — PAPERTRADE Top 100 "Setiap minggu" (SPEC pindaan 4 Dis 2026 (al)). Maya; tiada order; BUKAN Lejar.

  python3 cs_hadapan25.py kohort                 bina jejak_f3/kohort.json (100 ahli = CS23 TOP100 §5, dikunci; takrif registry F)
  python3 cs_hadapan25.py harga --ke DIR         harga 3 tahun semua saham alam (Yahoo) -> DIR (format stor; tidak dikomit)
  python3 cs_hadapan25.py jejak --stor DIR       tambah isyarat hari harga TERAKHIR ke isyarat.csv; nilai semua -> lejar.csv,
                                                 RINGKASAN.md (alam = semua saham alam backtest; 2,000 paling cair setiap bulan)
  python3 cs_hadapan25.py jejak                  yang sama pada stor harga repo (senarai Shariah; untuk ujian sahaja)
  python3 cs_hadapan25.py ntfy                   cetak satu baris ringkasan untuk notifikasi telefon (workflow jejak_f.yml)

Senarai kerja rasmi pengguna (17 Nov 2026) = Top 100 "Setiap minggu" (`hasil/CS23/TOP100.md` §5). Setup ini tidak memakai
tarikh laporan kewangan (larangan CS20), jadi isyarat hanya bergantung pada harga hingga hari isyarat dan data yang sudah
diumumkan sebelum hari itu (pertumbuhan hasil, `data/sec/sue.csv`). Log isyarat tetap tambah-sahaja (`isyarat.csv`) supaya
papertrade tidak berubah apabila tetingkap harga 3 tahun bergerak. Mekanik beli / jual / ukuran = `cs_hadapan19` (diuji).
"""
import argparse
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd

SINI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SINI)
import cs_cari as cari  # noqa: E402
import cs_hadapan as lama  # noqa: E402
import cs_hadapan19 as h19  # noqa: E402
import cs_lapis as lapis  # noqa: E402
import cs_param as kp  # noqa: E402

BS2 = h19.BS2
STOR = h19.STOR
KELUAR = os.path.join(BS2, 'jejak_f3')
SPEC = 'kajian/SPEC_CARIAN_SETUP.md pindaan 4 Dis 2026 (al)'
SKOR = os.path.join(SINI, 'hasil', 'CS23', 'skor.csv.gz')
GUNA, N_AHLI = 'Setiap minggu', 100
LARANG = ('QF01', 'QF02', 'QF03', 'QF04', 'QF07', 'QG01', 'QG02', 'QG03', 'QG04')      # tarikh laporan / kalendar (CS20)
MIN_BACAAN = h19.MIN_BACAAN
L_ISYARAT = ['tarikh_isyarat', 'saham', 'id', 'lewat', 'direkod']
L_HARI = ['tarikh', 'lewat', 'isyarat', 'setup', 'direkod']


def _p(f):
    return os.path.join(KELUAR, f)


# ---------- kohort ----------
def senarai_top():
    """ID Top 100 "Setiap minggu" ikut kedudukan (CS23)."""
    s = pd.read_csv(SKOR, usecols=['id', 'kegunaan', 'markah', 'top_guna'])
    s = s[(s.kegunaan == GUNA) & (s.top_guna > 0)].sort_values('top_guna')
    assert len(s) == N_AHLI and s.top_guna.tolist() == list(range(1, N_AHLI + 1)), len(s)
    return s


def bina_kohort():
    import cs_audit19 as a19
    reg = pd.read_csv(os.path.join(BS2, 'data', 'registry_F.csv'), dtype=str).fillna('').set_index('id')
    kq1, kq2 = [x[:4] for x in lapis.PASARAN], [x[:4] for x in lapis.KUMPULAN]
    grid = {n: (fam, p) for n, fam, p in kp.grid()}
    ahli = []
    for r in senarai_top().itertuples():
        g = reg.loc[r.id]
        b = g.takrif.split('|')
        assert b[2] in ('G6', 'H4'), (r.id, b)                   # kedua-duanya stop loss 4xATR14
        q = [x for x in (b[4].split('+') if len(b) > 4 else []) if x]
        assert all(k in kq1 or k in kq2 for k in q) and not set(q) & set(LARANG), (r.id, q)
        a = dict(id=r.id, kedudukan=int(r.top_guna), markah=round(float(r.markah), 1), takrif=g.takrif, pencetus=b[0],
                 fs=[int(x[1:]) - 1 for x in b[1].split('+') if x], pasaran=[k for k in q if k in kq1],
                 syarikat=[k for k in q if k in kq2], teks_prasyarat=g.prasyarat, teks_isyarat=g.masuk, teks_penapis=g.syarat)
        if b[0][0] == 'K':
            a.update(jenis='K', keluarga=grid[b[0]][0], param=grid[b[0]][1])
        elif b[0][0] in 'MN':
            _, modul, P = a19.tugas_benih([b[0]])[0]
            a.update(jenis='benih', modul=modul, param=P)
        else:
            a.update(jenis='P')
        ahli.append(a)
    os.makedirs(KELUAR, exist_ok=True)
    json.dump({'spec': SPEC, 'sumber': 'hasil/CS23/TOP100.md §5 (Top 100 "Setiap minggu")', 'alam': h19.TEKS_ALAM[True],
               'stop': '4xATR14', 'cara_pegang': 'B (rasmi CS23) dan 50 (sebelah-menyebelah)', 'ahli': ahli},
              open(_p('kohort.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'kohort Top 100 setiap minggu: {len(ahli)} ahli ->', _p('kohort.json'))


# ---------- prasyarat kumpulan / syarikat (sama dengan lapisan L2 backtest, `cs_lapis.bina`) ----------
def kumpulan_bar(pan, kod):
    """dict kod (QDxx / QExx / QF05 / QF06) -> ndarray bool setiap bar, logik `cs_prasyarat.kumpulan` dan `earnings`
    (sektor / industri dikira atas saham layak hari itu; pertumbuhan hasil = suku yang diumumkan SEBELUM hari bar)."""
    import cs_prasyarat as pr
    kod = sorted(set(kod))
    if not kod:
        return {}
    out = {}
    if any(k[1] in 'DE' for k in kod):
        sys.path.insert(0, cari.AKAR)
        from REVERSE.teras import data as RD
        df = pr.kumpulan(pr.bingkai(pan, RD.peta_sektor(sorted(set(pan['ticker']))), 'S')).sort_values('bar')
        assert (df.bar.to_numpy() == np.arange(len(pan['c']))).all()
        out.update({k: df[k[1:]].to_numpy(bool) for k in kod if k[1] in 'DE'})
    if any(k[1] == 'F' for k in kod):
        E = pr.earnings(pan)
        out.update({k: np.asarray(E[k[1:]], bool) for k in kod if k[1] == 'F'})
    return out


# ---------- larian harian ----------
def isyarat_hari(pan, PM, PK, PC, ahli, h):
    """Isyarat hari ke-h: senarai (saham, id)."""
    bar = np.flatnonzero((pan['hari'] == h) & pan['calon'])
    tk = pan['ticker'][pan['tid'][bar]]
    out = []
    for a in ahli:
        if not all(PM[k][h] for k in a['pasaran']):
            continue
        m = PC[a['pencetus']][bar].copy()
        for k in a['syarikat']:
            m &= PK[k][bar]
        for f in a['fs']:
            m &= pan['F'][f][bar] > 0
        out += [(t, a['id']) for t in tk[m]]
    return out


def jejak(stor=STOR, keluar=None, direkod=None, semua=False, alam=None):
    """semua=True: `stor` = folder `harga` (semua saham alam, `h19.tarik_harga`)."""
    global KELUAR
    if keluar:
        KELUAR = keluar
    warnings.filterwarnings('ignore')
    Kh = json.load(open(_p('kohort.json'), encoding='utf-8'))
    ahli = Kh['ahli']
    fr, idx = lama.muat_stor(stor)
    topeng = None
    if semua:
        dalam = set(h19.baca_alam(alam))
        fr = {t: g for t, g in fr.items() if t in dalam}
        topeng = h19.topeng_bulanan(fr, idx['SPY'].index)
    pan = h19.panel(fr, idx, topeng)
    hu = pan['hari_unik']
    PM = h19.pasaran_stor(pan, idx) if any(a['pasaran'] for a in ahli) else {}
    PK = kumpulan_bar(pan, [k for a in ahli for k in a['syarikat']])
    PC = h19.pencetus_semua(pan, fr, idx, ahli)
    direkod = direkod or pd.Timestamp.now('UTC').strftime('%Y-%m-%d %H:%M')
    H = h19.baca(_p('hari.csv'), L_HARI)
    siap = set(H.tarikh.astype(int)) if len(H) else set()
    akhir_h = len(hu) - 1
    mula_h = akhir_h if not siap else int(np.searchsorted(hu, max(siap), 'right'))      # larian pertama: hari terakhir sahaja
    for h in range(mula_h, akhir_h + 1):
        lewat = int(h < akhir_h)
        S = isyarat_hari(pan, PM, PK, PC, ahli, h)
        h19.tambah(_p('isyarat.csv'), L_ISYARAT,
                   [dict(tarikh_isyarat=int(hu[h]), saham=t, id=i, lewat=lewat, direkod=direkod) for t, i in S])
        h19.tambah(_p('hari.csv'), L_HARI, [dict(tarikh=int(hu[h]), lewat=lewat, isyarat=len({t for t, _ in S}),
                                                 setup=len({i for _, i in S}), direkod=direkod)])
    L = nilai(pan)
    p_st = os.path.join(stor, 'status.json')
    st = json.load(open(p_st)) if semua and os.path.exists(p_st) else {}
    layak = int((pan['calon'] & (pan['hari'] == akhir_h)).sum())
    lapor(pan, PM, Kh, L, h19.TEKS_ALAM[bool(semua)] + f'; saham layak hari ini: {layak}'
          + (f"; harga diperoleh bagi {st['ada_sesi']} daripada {st['alam']} saham" if st else ''))
    tulis_ringkas(pan, Kh, L)
    print(f"papertrade Top 100 setiap minggu ({'semua saham' if semua else 'stor Shariah'}; layak {layak}): harga hingga "
          f"{int(hu[-1])}; hari diproses {len(h19.baca(_p('hari.csv'), L_HARI))}; isyarat {len(L)}")


def nilai(pan):
    """Nilai SEMUA baris isyarat.csv (mekanik `cs_hadapan19.nilai`) -> lejar.csv (dijana semula; log isyarat tidak disentuh)."""
    asal = h19.KELUAR
    h19.KELUAR = KELUAR
    try:
        L = h19.nilai(pan)
    finally:
        h19.KELUAR = asal
    L = L.drop(columns=['tarikh_laporan', 'hingga'])
    L.to_csv(_p('lejar.csv'), index=False)
    return L


def ujian_p(ok):
    """Ujian lulus / gagal pindaan (al): senarai (teks, lulus)."""
    return [('P1 tangkap melebihi saham rawak', bool(ok['terus'] - ok['a_terus'] > 0)),
            ('P2 tambahan naik ≥ 5 % melebihi tambahan jatuh ≥ 5 %', bool(ok['arah'] > 0)),
            ('P3 kadar menang cara B melebihi saham rawak', bool(ok['menang_B'] - ok['a_menang_B'] > 0)),
            ('P3b kadar menang cara 50 melebihi saham rawak', bool(ok['menang_50'] - ok['a_menang_50'] > 0))]


def _n(v, d=4):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    return None if v != v else round(v, d)


def _iso(x):
    x = str(x).split('.')[0]
    return f'{x[:4]}-{x[4:6]}-{x[6:8]}' if len(x) == 8 and x.isdigit() else ''


def tulis_ringkas(pan, Kh, L, had=2500):
    """jejak_f3/ringkas.json untuk dashboard (db `papertrade/f3`, jana_db.py): ringkasan, belian esok (tutup, ATR14, stop
    anggaran = tutup - 4xATR14; stop sebenar dikira daripada harga buka), dipegang setiap saham, dan ringkasan setiap setup."""
    D = int(pan['hari_unik'][-1])
    H = h19.baca(_p('hari.csv'), L_HARI)
    kd = {a['id']: a['kedudukan'] for a in Kh['ahli']}
    ok = h19.ringkas(h19.unik(L)) if len(L) else dict(belian=0, terbuka=0, lengkap=0)
    A = L[L.diambil.astype(str) == '1'] if len(L) else L
    beli, pegang = [], []
    if len(A):
        tid = {t: j for j, t in enumerate(pan['ticker'])}
        hi = A[(A.tarikh_isyarat.astype(str) == str(D)) & (A.status_B == 'TUNGGU_BELI')]
        for t, g in hi.groupby('saham'):
            ids = sorted(set(g.id), key=lambda x: kd.get(x, 999))
            j = pan['mula'][tid[t] + 1] - 1 if t in tid else -1
            c, atr = (float(pan['c'][j]), float(pan['atr'][j])) if j >= 0 and int(pan['tarikh'][j]) == D else (np.nan, np.nan)
            beli.append(dict(s=t, id=ids, kd=kd.get(ids[0]), c=_n(c, 2), atr=_n(atr, 3), stop=_n(c - h19.ATR_STOP * atr, 2)))
        P = A[A.status_B.isin(['TERBUKA', 'JUAL_ESOK'])].copy()
        for c_ in ('harga_beli', 'harga_terkini', 'untung_B'):
            P[c_] = pd.to_numeric(P[c_], errors='coerce')
        for t, g in P.groupby('saham'):
            pegang.append(dict(s=t, n=len(g), b=_iso(g.tarikh_beli.min()), hb=_n(g.harga_beli.mean(), 2), hk=_n(g.harga_terkini.iloc[0], 2),
                               u=_n(g.untung_B.mean(), 2), js=int((g.status_B == 'JUAL_ESOK').sum())))
        pegang.sort(key=lambda r: (-r['n'], r['s']))
    semua = {k: _n(v) for k, v in ok.items()}
    setup = []
    for a in Kh['ahli']:
        g = L[L.id == a['id']] if len(L) else L
        if len(g):
            o = h19.ringkas(g)
            setup.append(dict(id=a['id'], kd=a['kedudukan'], **{k: _n(o[k]) for k in ('belian', 'terbuka', 'lengkap', 'terus', 'a_terus',
                                                                                     'menang_B', 'a_menang_B', 'untung_B', 'a_untung_B')}))
    doc = dict(spec=SPEC, sesi=_iso(D), hari=len(H), mula=_iso(H.tarikh.astype(int).min()) if len(H) else '',
               lewat=sum(1 for r in H.itertuples() if str(r.lewat) == '1' or h19.lewat_masa(r.tarikh, r.direkod)) if len(H) else 0,
               min_bacaan=MIN_BACAAN, semua=semua, dipegang=int(len(A[A.status_B.isin(['TERBUKA', 'JUAL_ESOK'])])) if len(A) else 0,
               ditutup=int((A.status_B == 'TUTUP').sum()) if len(A) else 0, n_pegang=len(pegang),
               ujian=[dict(t=t, lulus=v) for t, v in ujian_p(ok)] if ok['lengkap'] >= MIN_BACAAN else None,
               beli=beli, pegang=pegang[:had], setup=setup)
    json.dump(doc, open(_p('ringkas.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return doc


def lapor(pan, PM, Kh, L, alam_teks):
    try:
        sys.path.insert(0, os.path.join(BS2, 'standard'))
        import status_kad
        status = status_kad.baris()
    except Exception:
        status = '> **Status keputusan:** lihat `laporan/KAD_SKOR.md`; laporan ini BUKAN keputusan.'
    D = int(pan['hari_unik'][-1])
    H = h19.baca(_p('hari.csv'), L_HARI)
    p = lambda v, d=0: '–' if v != v else f'{v * 100:.{d}f}'
    u = lambda v: '–' if v != v else f'{v:+.1f}'
    kd = {a['id']: a['kedudukan'] for a in Kh['ahli']}
    hari_ini = L[L.tarikh_isyarat.astype(str) == str(D)] if len(L) else L
    beli = hari_ini[hari_ini.status_B == 'TUNGGU_BELI'] if len(L) else L
    buka = L[L.status_B.isin(['TERBUKA', 'JUAL_ESOK']) & (L.diambil.astype(str) == '1')] if len(L) else L
    n_lewat = sum(1 for r in H.itertuples() if str(r.lewat) == '1' or h19.lewat_masa(r.tarikh, r.direkod)) if len(H) else 0
    A = ['# Papertrade Top 100 setup "Setiap minggu" (maya; BUKAN keputusan wang sebenar)', '', status, '',
         f'Dijana `kajian/carian_setup/cs_hadapan25.py`; harga hingga {D}. Peraturan: `{SPEC}`. Tiada order. **Jangan sunting.**', '',
         '## Hari ini', '',
         f"- Hari diproses: {len(H)} (mula {H.tarikh.astype(int).min() if len(H) else '–'}); terlepas dan diisi lewat, atau direkod "
         f"selepas pasaran sesi berikutnya dibuka (dikecualikan daripada bacaan): {n_lewat}.",
         f"- Isyarat hari ini: {hari_ini.saham.nunique() if len(L) else 0} saham daripada "
         f"{hari_ini.id.nunique() if len(L) else 0} setup. Dagangan masih dipegang (cara B): {len(buka)}.", '',
         '## Belian esok (isyarat hari ini; beli pada harga buka sesi berikutnya; stop loss 4×ATR14 dari harga beli)', '']
    if len(beli):
        A += ['| Saham | Setup (kedudukan Top 100) |', '|---|---|']
        for t, g in beli.groupby('saham'):
            ids = sorted(set(g.id), key=lambda x: kd.get(x, 999))
            sel = ', '.join(f"`{x}` (#{kd.get(x, '–')})" for x in ids)
            A.append(f'| {t} | {sel} |')
    else:
        A.append('Tiada.')
    A += ['', '## Hasil setakat ini (isyarat tidak lewat; kurungan = saham rawak hari sama, dipegang cara sama)', '',
          '| Kumpulan | Belian | Belum ditutup | Tetingkap 20 sesi lengkap | Tangkap % | Naik ≥ 5 % | Jatuh ≥ 5 % | Menang % cara B | Purata % cara B | '
          'Menang % cara 50 | Purata % cara 50 |', '|---' * 11 + '|']

    def baris(nama, g):
        o = h19.ringkas(g)
        return (f"| {nama} | {o['belian']} | {o['terbuka']} | {o['lengkap']} | {p(o['terus'])} ({p(o['a_terus'])}) | {p(o['m5'])} ({p(o['a_m5'])}) | "
                f"{p(o['j5'])} ({p(o['a_j5'])}) | {p(o['menang_B'])} ({p(o['a_menang_B'])}) | {u(o['untung_B'])} ({u(o['a_untung_B'])}) | "
                f"{p(o['menang_50'])} ({p(o['a_menang_50'])}) | {u(o['untung_50'])} ({u(o['a_untung_50'])}) |"), o
    if len(L):
        b1, ok = baris('**Semua 100 setup (belian unik)**', h19.unik(L))
        A.append(b1)
        for a in Kh['ahli']:
            g = L[L.id == a['id']]
            if len(g):
                A.append(baris(f"#{a['kedudukan']} `{a['id']}`", g)[0])
    else:
        ok = dict(lengkap=0)
    A += ['', '## Ujian lulus / gagal (dibuat sekali)', '']
    if ok['lengkap'] >= MIN_BACAAN:
        A += [f"- {t}: **{'YA' if v else 'TIDAK'}**" for t, v in ujian_p(ok)]
        A.append(f"- Dibaca pada {ok['lengkap']} belian unik dengan tetingkap lengkap (perlu ≥ {MIN_BACAAN}). Bacaan pertama yang direkod dalam "
                 'nota serahan ialah bacaan rasmi; angka selepas itu maklumat sahaja.')
    else:
        A.append(f"**Belum cukup:** {ok['lengkap']} daripada {MIN_BACAAN} belian unik dengan tetingkap 20 sesi lengkap. Angka di atas belum boleh dibaca.")
    A += ['', '## Cara baca', '',
          '- Tangkap = naik ≥ 5 % minggu pertama DAN naik lagi hingga minggu ke-4 tanpa jatuh 8 %. Naik / Jatuh ≥ 5 % = pada tutup sesi ke-5.',
          '- Cara B (cara markah Top 100) = pegang sekurang-kurangnya 20 sesi, kemudian jual selepas tutup di bawah purata 20 hari '
          '(paling lama 126 sesi). Cara 50 = yang sama dengan purata 50 hari, tiada had masa. Stop loss 4×ATR14 dari harga beli pada '
          'kedua-duanya; tiada jualan pada hari beli; kos 0.5 %. Satu belian setiap (setup, saham) sehingga dijual.',
          '- Dagangan yang belum ditutup dinilai pada harga tutup terkini; cara yang sama bagi saham rawak.',
          f'- Isyarat ditulis sekali pada hari itu (`isyarat.csv`, tidak pernah dikira semula). Alam: {alam_teks}.', '']
    open(_p('RINGKASAN.md'), 'w', encoding='utf-8').write('\n'.join(A))


def pesan_ntfy():
    """Satu baris telefon (< 200 aksara) selepas hari baharu diproses: belian esok, dagangan dipegang / ditutup, kemajuan
    ujian lulus / gagal. Kosong jika belum ada hari diproses."""
    H = h19.baca(_p('hari.csv'), L_HARI)
    if not len(H):
        return ''
    D = str(int(H.tarikh.astype(int).max()))
    L = h19.baca(_p('lejar.csv'), [])
    if not len(L):
        return f'Sesi {D}: tiada isyarat; tiada dagangan. Ujian lulus/gagal: 0/{MIN_BACAAN} belian lengkap.'
    A = L[L.diambil.astype(str) == '1']
    beli = A[(A.tarikh_isyarat.astype(str) == D) & (A.status_B == 'TUNGGU_BELI')].saham.nunique()
    o = h19.ringkas(h19.unik(L))
    t = (f"Sesi {D}: {beli} saham beli buka esok. Dipegang {int(A.status_B.isin(['TERBUKA', 'JUAL_ESOK']).sum())}, "
         f"ditutup {int((A.status_B == 'TUTUP').sum())}.")
    if o['lengkap']:
        t += f" Tangkap {o['terus'] * 100:.0f}% (rawak {o['a_terus'] * 100:.0f}%)."
    return (t + f" Ujian lulus/gagal: {o['lengkap']}/{MIN_BACAAN} belian lengkap.")[:199]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('arahan', choices=['kohort', 'harga', 'jejak', 'ntfy'])
    ap.add_argument('--stor', help='folder harga semua saham (hasil `harga`)')
    ap.add_argument('--ke', help='destinasi `harga` (folder)')
    a = ap.parse_args(argv)
    if a.arahan != 'kohort' and os.path.exists(_p('JEDA')):
        print('papertrade Top 100 setiap minggu DIJEDA (jejak_f3/JEDA wujud): tiada apa-apa dibuat')
        return
    if a.arahan == 'kohort':
        bina_kohort()
    elif a.arahan == 'ntfy':
        print(pesan_ntfy())
    elif a.arahan == 'harga':
        h19.tarik_harga(a.ke)
    elif a.stor:
        jejak(stor=a.stor, semua=True)
    else:
        jejak()


if __name__ == '__main__':
    main()
