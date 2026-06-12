from album_mundial.album import AlbumMundial


def test_esperanza_al_comienzo():

    album = AlbumMundial(980, 7)

    assert album.esperanza_nuevas(0) == 7


def test_esperanza_al_final():

    album = AlbumMundial(980, 7)

    assert album.esperanza_nuevas(980) == 0
    
def test_prob_todas_nuevas():

    album = AlbumMundial(980, 7)

    assert album.prob_nuevas_exactas(0, 7) == 1


def test_prob_todas_repetidas():

    album = AlbumMundial(980, 7)

    assert album.prob_nuevas_exactas(980, 0) == 1
    
def test_distribucion_suma_uno():

    album = AlbumMundial(980, 7)

    total = sum(
        album.prob_nuevas_exactas(500, r)
        for r in range(8)
    )

    assert abs(total - 1) < 1e-10