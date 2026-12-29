"""Ce que le site de Yop2D dit de YopNext (son site a son propre dépôt, yopnext/yopnext.github.io, depuis le 29/12/2026)."""
SITE = 'https://yopnext.github.io/'

# phrase en gras, suite
REMPLACE = {
 'fr': ('YopNext est le futur remplaçant de Yop2D.',
        "Il est encore en test. En attendant, Yop2D reste disponible sur Google Play et continue de fonctionner. Ce sont deux applications séparées : un projet fait avec l'une ne s'ouvre pas dans l'autre."),
 'en': ('YopNext is the future replacement for Yop2D.',
        'It is still in testing. In the meantime, Yop2D stays available on Google Play and keeps working. They are two separate apps: a project made with one does not open in the other.'),
 'es': ('YopNext es el futuro sustituto de Yop2D.',
        'Todavía está en pruebas. Mientras tanto, Yop2D sigue disponible en Google Play y sigue funcionando. Son dos aplicaciones separadas: un proyecto hecho con una no se abre en la otra.'),
 'de': ('YopNext ist der künftige Nachfolger von Yop2D.',
        'Es wird noch getestet. Bis dahin bleibt Yop2D bei Google Play verfügbar und funktioniert weiter. Es sind zwei getrennte Apps: Ein Projekt aus der einen lässt sich nicht in der anderen öffnen.'),
 'it': ('YopNext è il futuro sostituto di Yop2D.',
        "È ancora in fase di test. Nel frattempo Yop2D resta disponibile su Google Play e continua a funzionare. Sono due app separate: un progetto fatto con una non si apre nell'altra."),
 'pt': ('O YopNext é o futuro substituto do Yop2D.',
        'Ele ainda está em teste. Enquanto isso, o Yop2D continua disponível no Google Play e continua funcionando. São dois aplicativos separados: um projeto feito em um não abre no outro.'),
 'ru': ('YopNext — будущая замена Yop2D.',
        'Он ещё тестируется. А пока Yop2D остаётся в Google Play и продолжает работать. Это два отдельных приложения: проект, созданный в одном, не открывается в другом.'),
 'id': ('YopNext adalah calon pengganti Yop2D.',
        'YopNext masih diuji. Sementara itu, Yop2D tetap tersedia di Google Play dan tetap berfungsi. Keduanya aplikasi terpisah: proyek yang dibuat di satu aplikasi tidak bisa dibuka di aplikasi lainnya.'),
 'tr': ("YopNext, Yop2D'nin yerini alacak yeni uygulamadır.",
        "Hâlâ test aşamasında. Bu sırada Yop2D, Google Play'de kalmaya ve çalışmaya devam ediyor. Bunlar iki ayrı uygulamadır: birinde yapılan proje diğerinde açılmaz."),
 'zh': ('YopNext 将来会取代 Yop2D。',
        '它仍在测试中。在此期间，Yop2D 仍可在 Google Play 下载，并能继续正常使用。它们是两个独立的应用：用其中一个制作的项目不能在另一个中打开。'),
 'ja': ('YopNext は将来 Yop2D に代わるアプリです。',
        'まだテスト中です。それまでの間、Yop2D は引き続き Google Play で入手でき、これまでどおり使えます。2 つは別々のアプリなので、片方で作ったプロジェクトをもう片方で開くことはできません。'),
 'ar': ('سيحلّ YopNext محلّ Yop2D في المستقبل.',
        'لا يزال قيد الاختبار. وحتى ذلك الحين يبقى Yop2D متاحًا على Google Play ويستمر في العمل. إنهما تطبيقان منفصلان: المشروع المصنوع بأحدهما لا يُفتح في الآخر.'),
 'fa': ('YopNext در آینده جای Yop2D را می\u200cگیرد.',
        'هنوز در حال آزمایش است. تا آن زمان، Yop2D در Google Play در دسترس می\u200cماند و به کار خود ادامه می\u200cدهد. این\u200cها دو برنامهٔ جدا هستند: پروژه\u200cای که با یکی ساخته شده در دیگری باز نمی\u200cشود.'),
}


def adresse(langue):
    return SITE + ("" if langue == "en" else langue + "/")
