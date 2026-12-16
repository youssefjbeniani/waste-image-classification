"""Accès aux 290 originaux de Garbage Classification v2, version 12."""
from pathlib import Path
import io, random, urllib.request, zipfile, hashlib, time, struct, zlib, http.client
from concurrent.futures import ThreadPoolExecutor
SEED = 42
URL = 'https://www.kaggle.com/api/v1/datasets/download/sumn2u/garbage-classification-v2?datasetVersionNumber=12'
ARCHIVE = Path("garbage-v12.zip")
CACHE = Path("images_cache")
EXPECTED = '142b1befc9faaabb27eac3cd6ab44c70c7a8aa939540f1733bbc2e9c9acac2a5'
# Chemins originaux figés lors du tirage L1 : ce sont des références, pas les images.
CHEMINS_L1 = ['original/plastic/plastic_74.jpg',
 'original/plastic/plastic_1203.jpg',
 'original/plastic/plastic_1044.jpg',
 'original/plastic/plastic_928.jpg',
 'original/plastic/plastic_1505.jpg',
 'original/plastic/plastic_145.jpg',
 'original/plastic/plastic_141.jpg',
 'original/plastic/plastic_1255.jpg',
 'original/plastic/plastic_919.jpg',
 'original/plastic/plastic_1187.jpg',
 'original/plastic/plastic_808.jpg',
 'original/plastic/plastic_926.jpg',
 'original/plastic/plastic_566.jpg',
 'original/plastic/plastic_1159.jpg',
 'original/plastic/plastic_65.jpg',
 'original/plastic/plastic_339.jpg',
 'original/plastic/plastic_1057.jpg',
 'original/plastic/plastic_1053.jpg',
 'original/plastic/plastic_1170.jpg',
 'original/plastic/plastic_1400.jpg',
 'original/plastic/plastic_1427.jpg',
 'original/plastic/plastic_492.jpg',
 'original/plastic/plastic_670.jpg',
 'original/plastic/plastic_1047.jpg',
 'original/plastic/plastic_596.jpg',
 'original/plastic/plastic_1365.jpg',
 'original/plastic/plastic_881.jpg',
 'original/plastic/plastic_759.jpg',
 'original/plastic/plastic_854.jpg',
 'original/plastic/plastic_334.jpg',
 'original/plastic/plastic_1404.jpg',
 'original/plastic/plastic_389.jpg',
 'original/plastic/plastic_647.jpg',
 'original/plastic/plastic_1510.jpg',
 'original/plastic/plastic_101.jpg',
 'original/plastic/plastic_960.jpg',
 'original/plastic/plastic_1292.jpg',
 'original/plastic/plastic_848.jpg',
 'original/plastic/plastic_34.jpg',
 'original/plastic/plastic_188.jpg',
 'original/plastic/plastic_1285.jpg',
 'original/plastic/plastic_1395.jpg',
 'original/plastic/plastic_969.jpg',
 'original/plastic/plastic_181.jpg',
 'original/plastic/plastic_1169.jpg',
 'original/plastic/plastic_261.jpg',
 'original/plastic/plastic_1177.jpg',
 'original/plastic/plastic_222.jpg',
 'original/plastic/plastic_195.jpg',
 'original/plastic/plastic_674.jpg',
 'original/plastic/plastic_1486.jpg',
 'original/plastic/plastic_1078.jpg',
 'original/plastic/plastic_906.jpg',
 'original/plastic/plastic_407.jpg',
 'original/plastic/plastic_55.jpg',
 'original/plastic/plastic_1228.jpg',
 'original/plastic/plastic_259.jpg',
 'original/plastic/plastic_1143.jpg',
 'original/plastic/plastic_579.jpg',
 'original/plastic/plastic_1539.jpg',
 'original/plastic/plastic_72.jpg',
 'original/plastic/plastic_700.jpg',
 'original/plastic/plastic_227.jpg',
 'original/plastic/plastic_625.jpg',
 'original/plastic/plastic_1352.jpg',
 'original/plastic/plastic_86.jpg',
 'original/plastic/plastic_1126.jpg',
 'original/paper/paper_1082.jpg',
 'original/paper/paper_215.jpg',
 'original/paper/paper_329.jpg',
 'original/paper/paper_1145.jpg',
 'original/paper/paper_224.jpg',
 'original/paper/paper_1184.jpg',
 'original/paper/paper_497.jpg',
 'original/paper/paper_308.jpg',
 'original/paper/paper_631.jpg',
 'original/paper/paper_968.jpg',
 'original/paper/paper_469.jpg',
 'original/paper/paper_1299.jpg',
 'original/paper/paper_479.jpg',
 'original/paper/paper_450.jpg',
 'original/paper/paper_182.jpg',
 'original/paper/paper_288.jpg',
 'original/paper/paper_991.jpg',
 'original/paper/paper_113.jpg',
 'original/paper/paper_919.jpg',
 'original/paper/paper_967.jpg',
 'original/paper/paper_1313.jpg',
 'original/paper/paper_780.jpg',
 'original/paper/paper_247.jpg',
 'original/paper/paper_13.jpg',
 'original/paper/paper_648.jpg',
 'original/paper/paper_496.jpg',
 'original/paper/paper_293.jpg',
 'original/paper/paper_976.jpg',
 'original/paper/paper_822.jpg',
 'original/paper/paper_20.jpg',
 'original/paper/paper_394.jpg',
 'original/paper/paper_1100.jpg',
 'original/paper/paper_218.jpg',
 'original/paper/paper_1057.jpg',
 'original/paper/paper_378.jpg',
 'original/paper/paper_535.jpg',
 'original/paper/paper_29.jpg',
 'original/paper/paper_112.jpg',
 'original/paper/paper_185.jpg',
 'original/paper/paper_841.jpg',
 'original/paper/paper_376.jpg',
 'original/paper/paper_188.jpg',
 'original/paper/paper_716.jpg',
 'original/paper/paper_525.jpg',
 'original/paper/paper_981.jpg',
 'original/paper/paper_641.jpg',
 'original/paper/paper_1261.jpg',
 'original/paper/paper_284.jpg',
 'original/paper/paper_1255.jpg',
 'original/paper/paper_250.jpg',
 'original/paper/paper_830.jpg',
 'original/paper/paper_79.jpg',
 'original/paper/paper_280.jpg',
 'original/paper/paper_874.jpg',
 'original/paper/paper_586.jpg',
 'original/paper/paper_872.jpg',
 'original/paper/paper_531.jpg',
 'original/paper/paper_463.jpg',
 'original/paper/paper_1253.jpg',
 'original/paper/paper_735.jpg',
 'original/paper/paper_705.jpg',
 'original/paper/paper_1166.jpg',
 'original/paper/paper_1085.jpg',
 'original/paper/paper_120.jpg',
 'original/paper/paper_1280.jpg',
 'original/paper/paper_953.jpg',
 'original/paper/paper_1293.jpg',
 'original/glass/glass_897.jpg',
 'original/glass/glass_690.jpg',
 'original/glass/glass_213.jpg',
 'original/glass/glass_535.jpg',
 'original/glass/glass_1115.jpg',
 'original/glass/glass_1708.jpg',
 'original/glass/glass_1701.jpg',
 'original/glass/glass_534.jpg',
 'original/glass/glass_299.jpg',
 'original/glass/glass_410.jpg',
 'original/glass/glass_1461.jpg',
 'original/glass/glass_456.jpg',
 'original/glass/glass_1019.jpg',
 'original/glass/glass_765.jpg',
 'original/glass/glass_1209.jpg',
 'original/glass/glass_693.jpg',
 'original/glass/glass_425.jpg',
 'original/glass/glass_82.jpg',
 'original/glass/glass_1490.jpg',
 'original/glass/glass_853.jpg',
 'original/glass/glass_617.jpg',
 'original/glass/glass_1625.jpg',
 'original/glass/glass_1203.jpg',
 'original/glass/glass_154.jpg',
 'original/glass/glass_237.jpg',
 'original/glass/glass_129.jpg',
 'original/glass/glass_272.jpg',
 'original/glass/glass_1003.jpg',
 'original/glass/glass_767.jpg',
 'original/glass/glass_762.jpg',
 'original/glass/glass_1484.jpg',
 'original/glass/glass_359.jpg',
 'original/glass/glass_840.jpg',
 'original/glass/glass_1327.jpg',
 'original/glass/glass_371.jpg',
 'original/glass/glass_1194.jpg',
 'original/glass/glass_589.jpg',
 'original/glass/glass_1549.jpg',
 'original/glass/glass_988.jpg',
 'original/glass/glass_613.jpg',
 'original/glass/glass_559.jpg',
 'original/glass/glass_1365.jpg',
 'original/glass/glass_1280.jpg',
 'original/glass/glass_1688.jpg',
 'original/glass/glass_841.jpg',
 'original/glass/glass_1296.jpg',
 'original/glass/glass_43.jpg',
 'original/glass/glass_871.jpg',
 'original/glass/glass_413.jpg',
 'original/glass/glass_10.jpg',
 'original/glass/glass_54.jpg',
 'original/glass/glass_1596.jpg',
 'original/glass/glass_336.jpg',
 'original/glass/glass_1033.jpg',
 'original/glass/glass_1204.jpg',
 'original/glass/glass_1668.jpg',
 'original/glass/glass_97.jpg',
 'original/glass/glass_923.jpg',
 'original/glass/glass_1565.jpg',
 'original/glass/glass_144.jpg',
 'original/glass/glass_1104.jpg',
 'original/glass/glass_1442.jpg',
 'original/glass/glass_481.jpg',
 'original/glass/glass_1143.jpg',
 'original/glass/glass_1156.jpg',
 'original/glass/glass_785.jpg']

CHEMINS_B = ['original/glass/glass_1048.jpg',
 'original/glass/glass_1092.jpg',
 'original/glass/glass_1196.jpg',
 'original/glass/glass_1247.jpg',
 'original/glass/glass_1271.jpg',
 'original/glass/glass_1427.jpg',
 'original/glass/glass_1495.jpg',
 'original/glass/glass_198.jpg',
 'original/glass/glass_24.jpg',
 'original/glass/glass_257.jpg',
 'original/glass/glass_333.jpg',
 'original/glass/glass_351.jpg',
 'original/glass/glass_357.jpg',
 'original/glass/glass_375.jpg',
 'original/glass/glass_403.jpg',
 'original/glass/glass_417.jpg',
 'original/glass/glass_427.jpg',
 'original/glass/glass_438.jpg',
 'original/glass/glass_440.jpg',
 'original/glass/glass_515.jpg',
 'original/glass/glass_538.jpg',
 'original/glass/glass_586.jpg',
 'original/glass/glass_629.jpg',
 'original/glass/glass_72.jpg',
 'original/glass/glass_787.jpg',
 'original/glass/glass_81.jpg',
 'original/glass/glass_875.jpg',
 'original/glass/glass_904.jpg',
 'original/glass/glass_974.jpg',
 'original/glass/glass_979.jpg',
 'original/paper/paper_1043.jpg',
 'original/paper/paper_1144.jpg',
 'original/paper/paper_1170.jpg',
 'original/paper/paper_1172.jpg',
 'original/paper/paper_1221.jpg',
 'original/paper/paper_127.jpg',
 'original/paper/paper_202.jpg',
 'original/paper/paper_286.jpg',
 'original/paper/paper_357.jpg',
 'original/paper/paper_365.jpg',
 'original/paper/paper_399.jpg',
 'original/paper/paper_458.jpg',
 'original/paper/paper_473.jpg',
 'original/paper/paper_490.jpg',
 'original/paper/paper_504.jpg',
 'original/paper/paper_514.jpg',
 'original/paper/paper_529.jpg',
 'original/paper/paper_57.jpg',
 'original/paper/paper_572.jpg',
 'original/paper/paper_616.jpg',
 'original/paper/paper_622.jpg',
 'original/paper/paper_684.jpg',
 'original/paper/paper_691.jpg',
 'original/paper/paper_762.jpg',
 'original/paper/paper_792.jpg',
 'original/paper/paper_839.jpg',
 'original/paper/paper_870.jpg',
 'original/paper/paper_878.jpg',
 'original/paper/paper_914.jpg',
 'original/paper/paper_930.jpg',
 'original/plastic/plastic_1002.jpg',
 'original/plastic/plastic_102.jpg',
 'original/plastic/plastic_1154.jpg',
 'original/plastic/plastic_1190.jpg',
 'original/plastic/plastic_12.jpg',
 'original/plastic/plastic_1214.jpg',
 'original/plastic/plastic_1230.jpg',
 'original/plastic/plastic_1432.jpg',
 'original/plastic/plastic_1464.jpg',
 'original/plastic/plastic_1555.jpg',
 'original/plastic/plastic_167.jpg',
 'original/plastic/plastic_177.jpg',
 'original/plastic/plastic_372.jpg',
 'original/plastic/plastic_411.jpg',
 'original/plastic/plastic_427.jpg',
 'original/plastic/plastic_503.jpg',
 'original/plastic/plastic_504.jpg',
 'original/plastic/plastic_526.jpg',
 'original/plastic/plastic_543.jpg',
 'original/plastic/plastic_612.jpg',
 'original/plastic/plastic_63.jpg',
 'original/plastic/plastic_661.jpg',
 'original/plastic/plastic_69.jpg',
 'original/plastic/plastic_716.jpg',
 'original/plastic/plastic_742.jpg',
 'original/plastic/plastic_756.jpg',
 'original/plastic/plastic_804.jpg',
 'original/plastic/plastic_868.jpg',
 'original/plastic/plastic_879.jpg',
 'original/plastic/plastic_968.jpg']

class ArchiveDistante(io.RawIOBase):
    """Accès ZIP par plages d'octets HTTP, sans téléchargement intégral."""
    def __init__(self, url):
        with urllib.request.urlopen(url, timeout=60) as rep:
            self.url = rep.geturl()
            self.taille = int(rep.headers["Content-Length"])
        self.pos = 0
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, offset, whence=0):
        self.pos = offset if whence == 0 else (self.pos if whence == 1 else self.taille) + offset
        return self.pos
    def read(self, n=-1):
        fin = self.taille if n < 0 else min(self.taille, self.pos+n)
        if fin <= self.pos: return b""
        for tentative in range(5):
            try:
                req = urllib.request.Request(self.url, headers={"Range":f"bytes={self.pos}-{fin-1}"})
                with urllib.request.urlopen(req, timeout=60) as rep:
                    if rep.status != 206: raise OSError("Le serveur ne prend pas en charge les plages HTTP.")
                    data = rep.read()
                if len(data) != fin-self.pos: raise OSError("Réponse HTTP incomplète.")
                self.pos = fin
                return data
            except (OSError, TimeoutError, http.client.IncompleteRead):
                if tentative == 4: raise
                time.sleep(tentative + 1)

def ouvrir_archive():
    return zipfile.ZipFile(ARCHIVE if ARCHIVE.is_file() else ArchiveDistante(URL))

def selection(z):
    images = [p for p in z.namelist() if p.startswith("original/") and
              Path(p).suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"} and "__MACOSX" not in p]
    assert len(images) == 12259, "La version de la source ne correspond pas à la sélection attendue."
    rng = random.Random(SEED)
    a = [p for mat, n in [("plastic",67), ("paper",67), ("glass",66)]
            for p in rng.sample(sorted(p for p in images if Path(p).parent.name == mat), n)]

    rng = random.Random(2026)
    reste = sorted(set(images) - set(a))
    b = [p for mat in ("plastic", "paper", "glass")
         for p in rng.sample([p for p in reste if Path(p).parent.name == mat], 30)]
    return a + sorted(b)

def recuperer_images():
    # Parcours d'inventaire puis lecture des fichiers sélectionnés.
    if all((CACHE / p).is_file() for p in CHEMINS_L1 + CHEMINS_B):
        chemins = CHEMINS_L1 + CHEMINS_B
        print("290 images disponibles en cache (intégrité vérifiée ci-dessous).")
    else:
        chemins = telecharger_images()
    h = [hashlib.sha256((CACHE / p).read_bytes()).hexdigest() for p in chemins]
    empreinte = hashlib.sha256("\n".join(f"{p}:{s}" for p,s in zip(chemins,h)).encode()).hexdigest()
    assert empreinte == EXPECTED, "Le cache ou la version ne correspond pas à la sélection attendue. Supprimez images_cache puis relancez."
    assert len(set(h)) == 290, "Doublons binaires détectés."
    return chemins[:200], chemins[200:]

def telecharger_images():
    try:
        with ouvrir_archive() as z:
            chemins = selection(z)
            assert chemins == CHEMINS_L1 + CHEMINS_B, "Le tirage diffère de celui du projet."
            print("Sous-ensemble original :", len(chemins), "images")
            distant = z.fp if isinstance(z.fp, ArchiveDistante) else None
            infos = {p:z.getinfo(p) for p in chemins}
            def recuperer(p):
                dest = CACHE / p
                if not dest.is_file():
                    if distant is None:
                        brut = z.read(p)  # contrôle CRC ZIP intégré
                    else:
                        info = infos[p]
                        # Une plage par image : en-tête local + données compressées.
                        flux = ArchiveDistante.__new__(ArchiveDistante)
                        flux.url, flux.taille, flux.pos = distant.url, distant.taille, info.header_offset
                        taille = min(info.compress_size + 2048, flux.taille-flux.pos)
                        # Fractionner les rares fichiers volumineux en cas de coupure.
                        donnees = b"".join(flux.read(min(1024*1024,taille-i))
                                           for i in range(0,taille,1024*1024))
                        if donnees[:4] != b"PK\x03\x04": raise OSError("En-tête ZIP inattendu")
                        nom, extra = struct.unpack_from("<HH",donnees,26)
                        debut = 30+nom+extra
                        comp = donnees[debut:debut+info.compress_size]
                        if info.compress_type == zipfile.ZIP_DEFLATED: brut = zlib.decompress(comp,-15)
                        elif info.compress_type == zipfile.ZIP_STORED: brut = comp
                        else: raise OSError("Compression ZIP non prise en charge")
                        if len(brut)!=info.file_size or zlib.crc32(brut)!=info.CRC: raise OSError("CRC ZIP invalide")
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(brut)
            if distant is None:
                for pos,p in enumerate(chemins,1):
                    recuperer(p)
                    if pos % 50 == 0: print(f"{pos}/290 images disponibles")
            else:
                with ThreadPoolExecutor(max_workers=5) as pool:
                    for pos,_ in enumerate(pool.map(recuperer,chemins),1):
                        if pos % 50 == 0: print(f"{pos}/290 images disponibles")
    except Exception as e:
        raise RuntimeError("Accès automatique indisponible. Téléchargez la version 12 via le lien du README, nommez-la garbage-v12.zip et relancez.") from e
    return chemins

