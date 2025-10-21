{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "d89ebcd7",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "✅ Terminé : 8629 fichiers modifiés, 457066 lignes réécrites (0 ignorées).\n"
     ]
    }
   ],
   "source": [
    "import pathlib\n",
    "\n",
    "# --- CONFIG ---\n",
    "# Dossier racine de tes labels (adapte le chemin selon ton arborescence)\n",
    "ROOT = pathlib.Path(\"../data/labels/\")\n",
    "\n",
    "# Mapping ancien_id -> nouveau_id\n",
    "REMAP = {\n",
    "    0: 0,  # pedestrian → person\n",
    "    1: 0,  # people → person\n",
    "    2: 1,  # bicycle → bicycle\n",
    "    9: 2,  # motor → motorcycle\n",
    "    6: 2,  # tricycle → motorcycle\n",
    "    7: 2,  # awning-tricycle → motorcycle\n",
    "    3: 3,  # car → car\n",
    "    4: 3,  # van → car\n",
    "    5: 4,  # truck → truck\n",
    "    8: 5,  # bus → bus\n",
    "}\n",
    "\n",
    "# Classes à ignorer complètement (aucune ici)\n",
    "IGNORE = set()   # ex: {10, 11}\n",
    "\n",
    "# --- SCRIPT ---\n",
    "count_files, count_lines, count_skipped = 0, 0, 0\n",
    "\n",
    "for split in [\"train\", \"val\", \"test\"]:\n",
    "    path = ROOT / split\n",
    "    if not path.exists():\n",
    "        print(f\"⚠️ Dossier manquant : {path}\")\n",
    "        continue\n",
    "\n",
    "    for txt_path in path.rglob(\"*.txt\"):\n",
    "        lines = txt_path.read_text().strip().splitlines()\n",
    "        new_lines = []\n",
    "\n",
    "        for line in lines:\n",
    "            if not line.strip():\n",
    "                continue\n",
    "            cls, *rest = line.split()\n",
    "            cls = int(cls)\n",
    "\n",
    "            if cls in IGNORE:\n",
    "                count_skipped += 1\n",
    "                continue\n",
    "            if cls not in REMAP:\n",
    "                print(f\"⚠️ Classe inconnue ({cls}) dans {txt_path}\")\n",
    "                continue\n",
    "\n",
    "            new_cls = REMAP[cls]\n",
    "            new_lines.append(f\"{new_cls} \" + \" \".join(rest))\n",
    "            count_lines += 1\n",
    "\n",
    "        txt_path.write_text(\"\\n\".join(new_lines))\n",
    "        count_files += 1\n",
    "\n",
    "print(f\"✅ Terminé : {count_files} fichiers modifiés, {count_lines} lignes réécrites ({count_skipped} ignorées).\")\n"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "dl_env",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.11.13"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
