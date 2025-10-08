from django.db import models
from .consts import MAX_RATE

RATE_CHOICES = [(x, str(x)) for x in range(0,MAX_RATE + 1)]


SYURUI = (('考察','考察'),('つぶやき','つぶやき'),('豆知識','豆知識'),('その他','その他'))
FLOOR = (('1階の執事', '1階の執事'),('2階の執事','2階の執事'),('3階の執事', '3階の執事'),('地下の執事','地下の執事'),('別邸1階の執事', '別邸1階の執事'),('別邸2階の執事', '別邸2階の執事'))
AKUMA = (('ベリアン・クライアン','ベリアン・クライアン'),('ロノ・フォンティーヌ', 'ロノ・フォンティーヌ'),('バスティン・ケリー', 'バスティン・ケリー'),
('ハウレス・クリフォード','ハウレス・クリフォード'),('ボスキ・アリーナス','ボスキ・アリーナス'),('アモン・リード','アモン・リード'),('フェネス・オズワルド','フェネス・オズワルド'),
('ルカス・トンプシー','ルカス・トンプシー'),('ナック・シュタイン','ナック・シュタイン'),('ラムリ・ベネット','ラムリ・ベネット'),
('ミヤジ・オルディア','ミヤジ・オルディア'),('フルーレ・ガルシア','フルーレ・ガルシア'),('ラト・バッカ','ラト・バッカ'),
('カワカミ・ハナマル','カワカミ・ハナマル'),('シノノメ・ユーハン','シノノメ・ユーハン'),('テディ・ブラウン','テディ・ブラウン'),
('ベレン・クライアン','ベレン・クライアン'),('シロ','シロ'))

class Akuma(models.Model):
    character = models.CharField(
        max_length=100,
        choices = AKUMA
        )
    text = models.TextField()
    floor = models.CharField(
        max_length=100,
        choices = FLOOR
    )
    thumbnail = models.ImageField(null=True, blank=True)
    kinds = models.CharField(
        max_length=100,
        choices = SYURUI
    )
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)




    def __str__(self):
        return self.character


class Review(models.Model):
    akuma = models.ForeignKey(Akuma, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    text = models.TextField()
    rate = models.IntegerField(choices=RATE_CHOICES)
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)

    def __str__(self):
        return self.title


