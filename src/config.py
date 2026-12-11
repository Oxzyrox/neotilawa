# mimi is a nice cat 
# github : https://github.com/MohssineX
# Copyright (C) 2026 Mohssine <https://github.com/MohssineX>
# SPDX-License-Identifier: GPL-3.0-only

# config.py

appName = "TilawaPlayer"

# COLOR variables

COLOR_GREEN = "\033[32m"
COLOR_YELLOW = "\033[33m"
COLOR_RED = "\033[31m"
COLOR_RESET = "\033[0m"

timeoutCfg = 5

chunkDownload = 65536

reciters = f"""{COLOR_YELLOW}╭─────────────────────────────────────────────────────────────────╮{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [1] Abdul Basit Abdus Samad    │ [16] Ali Jaber                 {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [2] Mahmoud Khalil Al-Husary   │ [17] Bandar Baleela            {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [3] Mohamed Siddiq Al-Minshawi │ [18] Khalid Al-Jalil           {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [4] Mishary Rashid Alafasy     │ [19] Abdullah Basfar           {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [5] Maher Al-Muaiqly           │ [20] Salah Bukhatir            {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [6] Yasser Al-Dosari           │ [21] Abdul Mohsen Al-Qasim     {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [7] Saad Al-Ghamdi             │ [22] Abdullah Al-Juhany        {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [8] Saud Al-Shuraim            │ [23] Salah Al-Budair           {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [9] Ahmed Al-Ajmi              │ [24] Hani Al-Rifai             {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [10] Abdul Rahman Al-Sudais    │ [25] Mohamed Gibril            {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [11] Abu Bakr Al-Shatri        │ [26] Mahmoud Ali Al-Banna      {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [12] Muhammad Ayyoub           │ [27] Mustafa Ismail            {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [13] Nasser Al-Qatami          │ [28] Abdul Bari Al-Thubaity    {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [14] Ali Al-Hudhaifi           │ [29] Wadee Al-Yamani           {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}│{COLOR_GREEN} [15] Khalifa Al-Tunaiji        │ [30] Khalid Al-Qahtani         {COLOR_YELLOW}│{COLOR_RESET}
{COLOR_YELLOW}╰─────────────────────────────────────────────────────────────────╯{COLOR_RESET}"""

reciters_urls = {

    "1" : "https://server7.mp3quran.net/basit/",
    "2" : "https://server13.mp3quran.net/husr/",
    "3" : "https://server10.mp3quran.net/minsh/",
    "4" : "https://server8.mp3quran.net/afs/",
    "5" : "https://server12.mp3quran.net/maher/",
    "6" : "https://server11.mp3quran.net/yasser/",
    "7" : "https://server7.mp3quran.net/s_gmd/",
    "8" : "https://server7.mp3quran.net/shur/",
    "9" : "https://server10.mp3quran.net/ajm/",
    "10" : "https://server11.mp3quran.net/sds/",
    "11" : "https://server11.mp3quran.net/shatri/",
    "12" : "https://server8.mp3quran.net/ayyub/",
    "13" : "https://server6.mp3quran.net/qtm/",
    "14" : "https://server9.mp3quran.net/hthfi/",
    "15" : "https://server12.mp3quran.net/tnjy/",
    "16" : "https://server11.mp3quran.net/a_jbr/",
    "17" : "https://server6.mp3quran.net/balilah/",
    "18" : "https://server10.mp3quran.net/jleel/",
    "19" : "https://server6.mp3quran.net/bsfr/",
    "20" : "https://server8.mp3quran.net/bu_khtr/",
    "21" : "https://server8.mp3quran.net/qasm/",
    "22" : "https://server13.mp3quran.net/jhn/",
    "23" : "https://server6.mp3quran.net/s_bud/",
    "24" : "https://server8.mp3quran.net/hani/",
    "25" : "https://server8.mp3quran.net/jbrl/",
    "26" : "https://server8.mp3quran.net/bna/",
    "27" : "https://server8.mp3quran.net/mustafa/",
    "28" : "https://server6.mp3quran.net/thubti/",
    "29" : "https://server6.mp3quran.net/wdee3/",
    "30" : "https://server10.mp3quran.net/qht/",

}


Names_SURAHS = {
    1: "elFatiha",
    2: "elBaqara",
    3: "Al3imran",
    4: "elNisaa",
    5: "elMaida",
    6: "elAn3am",
    7: "elA3raf",
    8: "elAnfal",
    9: "elTawba",
    10: "Yunus",
    11: "Houd",
    12: "Youssouf",
    13: "elRa3d",
    14: "Ibrahim",
    15: "elHijr",
    16: "elNahl",
    17: "elIsra",
    18: "elKahf",
    19: "Mariam",
    20: "Taha",
    21: "elAnbiya",
    22: "elHajj",
    23: "elMouminoun",
    24: "elNour",
    25: "elFurqan",
    26: "elSho3ara",
    27: "elNaml",
    28: "elQasas",
    29: "el3Ankabut",
    30: "elRoum",
    31: "Luqman",
    32: "elSajda",
    33: "elAhzab",
    34: "Saba",
    35: "Fatir",
    36: "Yasin",
    37: "elSaffat",
    38: "Sad",
    39: "elZumar",
    40: "Ghafir",
    41: "Fussilat",
    42: "elShura",
    43: "elZukhruf",
    44: "elDukhan",
    45: "elJathiya",
    46: "elAhqaf",
    47: "Muhammad",
    48: "elFath",
    49: "elHujurat",
    50: "Qaf",
    51: "elDhariyat",
    52: "elTur",
    53: "elNajm",
    54: "elQamar",
    55: "elRahman",
    56: "elWaqia",
    57: "elHadid",
    58: "elMujadila",
    59: "elHashr",
    60: "elMumtahana",
    61: "elSaff",
    62: "elJumua",
    63: "elMunafiqun",
    64: "elTaghabun",
    65: "elTalaq",
    66: "elTahrim",
    67: "elMulk",
    68: "elQalam",
    69: "elHaqqa",
    70: "elMaarij",
    71: "Nuh",
    72: "elJinn",
    73: "elMuzzammil",
    74: "elMuddaththir",
    75: "elQiyama",
    76: "elInsan",
    77: "elMursalat",
    78: "elNaba",
    79: "elNaziat",
    80: "Abasa",
    81: "elTakwir",
    82: "elInfitar",
    83: "elMutaffifin",
    84: "elInshiqaq",
    85: "elBuruj",
    86: "elTariq",
    87: "elAla",
    88: "elGhashiya",
    89: "elFajr",
    90: "elBalad",
    91: "elShams",
    92: "elLayl",
    93: "elDuha",
    94: "elSharh",
    95: "elTin",
    96: "elAlaq",
    97: "elQadr",
    98: "elBayyina",
    99: "elZalzala",
    100: "elAdiyat",
    101: "elQaria",
    102: "elTakathur",
    103: "elAsr",
    104: "elHumaza",
    105: "elFil",
    106: "Quraysh",
    107: "elMaun",
    108: "elKawthar",
    109: "elKafirun",
    110: "elNasr",
    111: "elMasad",
    112: "elIkhlas",
    113: "elFalaq",
    114: "elNas",
}
