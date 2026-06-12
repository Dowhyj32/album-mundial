from math import comb


class AlbumMundial:

    def __init__(self, total_figus, figus_por_pack=7):

        self.N = total_figus
        self.m = figus_por_pack

    def esperanza_nuevas(self, k):

        p = (self.N - k) / self.N

        return self.m * p

    def prob_nuevas_exactas(self, k, r):

        p = (self.N - k) / self.N

        return (
            comb(self.m, r)
            * p**r
            * (1-p)**(self.m-r)
        )
        
    def distribucion_pack(self, k):

        return {
            r: self.prob_nuevas_exactas(k, r)
            for r in range(self.m + 1)
        }