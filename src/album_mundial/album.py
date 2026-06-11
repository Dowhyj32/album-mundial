from math import comb


class AlbumMundial:

    def __init__(self, total_figus, figus_por_pack=7):

        self.N = total_figus
        self.m = figus_por_pack

    def prob_nuevas_exactas(self, k, r):

        p = (self.N - k) / self.N

        return (
            comb(self.m, r)
            * p**r
            * (1 - p)**(self.m - r)
        )

    def esperanza_nuevas(self, k):

        p = (self.N - k) / self.N

        return self.m * p