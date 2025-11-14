import pymorphy2
import re
class LemmaPhrase():
    def __new__(cls):
        if not hasattr(cls, 'instance'):
            cls.instance = super(LemmaPhrase, cls).__new__(cls)
        return cls.instance

    # список стоп-слов (предлоги, союзы, частицы)
    stopwords = {
        "в", "на", "для", "и", "с", "по", "о", "к", "от", "до", "за", "у",
        "над", "под", "про", "об", "при", "из", "во", "со", "без", "через",
        "а", "но", "что", "как", "же", "ли", "то", "не"
    }

    def __init__(self):
        self.morph = pymorphy2.MorphAnalyzer()


    def lemmatize_phrase(self,phrase: str) -> str:
        """Приводит фразу к леммам, убирая служебные слова"""
        words = re.findall(r"[а-яА-ЯёЁ]+", phrase.lower())
        lemmas = [self.morph.parse(w)[0].normal_form for w in words if w not in self.stopwords]
        return " ".join(lemmas)
