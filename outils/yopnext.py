"""Ce que le site de Yop2D dit de YopNext (son site a son propre dépôt, yopnext/yopnext.github.io, depuis le 29/12/2026).
JAMAIS « en test » ni « version de test » (01/01/2027, décision de l'utilisateur : YopNext est stable, Google Play n'est pas une finalité)."""
SITE = 'https://yopnext.github.io/'

# phrase en gras, suite
REMPLACE = {
 'fr': ('YopNext est le successeur de Yop2D.',
        "Yop2D reste disponible sur Google Play et continue de fonctionner. Ce sont deux applications séparées : un projet fait avec l'une ne s'ouvre pas dans l'autre."),
 'en': ('YopNext is the successor to Yop2D.',
        'Yop2D stays available on Google Play and keeps working. They are two separate apps: a project made with one does not open in the other.'),
 'es': ('YopNext es el sucesor de Yop2D.',
        'Yop2D sigue disponible en Google Play y sigue funcionando. Son dos aplicaciones separadas: un proyecto hecho con una no se abre en la otra.'),
 'de': ('YopNext ist der Nachfolger von Yop2D.',
        'Yop2D bleibt bei Google Play verfügbar und funktioniert weiter. Es sind zwei getrennte Apps: Ein Projekt aus der einen lässt sich nicht in der anderen öffnen.'),
 'it': ('YopNext è il successore di Yop2D.',
        "Yop2D resta disponibile su Google Play e continua a funzionare. Sono due app separate: un progetto fatto con una non si apre nell'altra."),
 'pt': ('O YopNext é o sucessor do Yop2D.',
        'O Yop2D continua disponível no Google Play e continua funcionando. São dois aplicativos separados: um projeto feito em um não abre no outro.'),
 'ru': ('YopNext — преемник Yop2D.',
        'Yop2D остаётся в Google Play и продолжает работать. Это два отдельных приложения: проект, созданный в одном, не открывается в другом.'),
 'id': ('YopNext adalah penerus Yop2D.',
        'Yop2D tetap tersedia di Google Play dan tetap berfungsi. Keduanya aplikasi terpisah: proyek yang dibuat di satu aplikasi tidak bisa dibuka di aplikasi lainnya.'),
 'tr': ("YopNext, Yop2D'nin halefidir.",
        "Yop2D, Google Play'de kalmaya ve çalışmaya devam ediyor. Bunlar iki ayrı uygulamadır: birinde yapılan proje diğerinde açılmaz."),
 'zh': ('YopNext 是 Yop2D 的继任者。',
        'Yop2D 仍可在 Google Play 下载，并能继续正常使用。它们是两个独立的应用：用其中一个制作的项目不能在另一个中打开。'),
 'ja': ('YopNext は Yop2D の後継アプリです。',
        'Yop2D は引き続き Google Play で入手でき、これまでどおり使えます。2 つは別々のアプリなので、片方で作ったプロジェクトをもう片方で開くことはできません。'),
 'ar': ('YopNext هو خليفة Yop2D.',
        'يبقى Yop2D متاحًا على Google Play ويستمر في العمل. إنهما تطبيقان منفصلان: المشروع المصنوع بأحدهما لا يُفتح في الآخر.'),
 'fa': ('YopNext جانشین Yop2D است.',
        'Yop2D در Google Play در دسترس می‌ماند و به کار خود ادامه می‌دهد. این‌ها دو برنامهٔ جدا هستند: پروژه‌ای که با یکی ساخته شده در دیگری باز نمی‌شود.'),
}


def adresse(langue):
    return SITE + ("" if langue == "en" else langue + "/")
