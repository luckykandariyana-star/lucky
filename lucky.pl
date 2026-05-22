% fakta hari
hari(senin).
hari(selasa).
hari(rabu).
hari(kamis).
hari(jumat).
hari(sabtu).
hari(minggu).

% aturan cek akhir pekan
akhir_pekan(Hari) :-
    Hari = sabtu;
    Hari = minggu.

% program utama
cek_hari :-
    write('Masukkan nama hari: '),
    read(Input),
    ( hari(Input) ->
        write('Hari ditemukan: '), write(Input), nl,
        ( akhir_pekan(Input) ->
            write('Termasuk: Akhir Pekan'), nl
        ;
            write('Termasuk: Hari Kerja'), nl
        )
    ;
        write('Hari tidak ditemukan'), nl
    ).