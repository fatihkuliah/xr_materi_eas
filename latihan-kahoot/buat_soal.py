"""Generate soal/kuis4.json, kuis5.json, w14.json.
Isi: soal Kahoot asli (dari kuis/data + scripts/alasan.py) + soal latihan baru (di bawah).
Pakai: python3 latihan-kahoot/buat_soal.py
Format soal baru (ringkas):
  ('q',  pertanyaan, [opsi_benar, salah1, salah2, salah3], pembahasan)  -> opsi diacak, kunci ikut
  ('tf', pernyataan, True/False, pembahasan)
  ('m',  pertanyaan, [opsi...], [index_benar...], pembahasan)          -> pilih lebih dari satu
"""
import json, os, random, re, sys

H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(H)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from alasan import A  # (kuis, no) -> (kenapa benar, kenapa yang lain salah) dalam format LaTeX

TITLE = {4: 'Kuis 4 · W09–W11 Tracking, scan & generated asset',
         5: 'Kuis 5 · W12–W13 Performance & audio',
         14: 'Latihan W14 · Says who? Evaluasi XR'}

def plain(s):  # LaTeX -> teks biasa
    for a, b in [("``", '"'), ("''", '"'), ('\\%', '%'), ('\\_', '_'), ('$\\to$', '→'), ('--', '–'),
                 ('\\&', '&'), ('\\div', '÷'), ('\\times', '×'), ('\\tfrac12', '½'), ('\\tfrac14', '¼'), ('{,}', ','),
                 ('$>$', '>'), ('$<$', '<'), ('$=$', '='), ('$-1$', '−1')]:
        s = s.replace(a, b)
    s = re.sub(r'\\(?:emph|textbf|texttt|istilah)\{([^}]*)\}', r'\1', s)
    return s.replace('$', '').replace('\\ ', ' ').replace('  ', ' ')

N = {}
N[4] = [
# W09 tracking
('q', 'How many numbers describe a camera pose?', ['6', '3', '4', '9'], 'Posisi x, y, z dan orientation yaw, pitch, roll = 6DoF.'),
('q', 'A camera "lens" in the course model is described by…', ['Focal length and image centre', 'Position and orientation', 'Yaw, pitch and roll', 'Frame rate and resolution'], 'Lens = intrinsic: focal length + image centre, yang menentukan field of view.'),
('q', 'Tracking goes from ___; rendering goes from ___.', ['Image to pose; pose to image', 'Pose to image; image to pose', 'Map to pose; pose to map', 'IMU to camera; camera to IMU'], 'Tracking: "kalau aku melihat ini, aku di mana?" Rendering: kamera virtual menggambar dari pose.'),
('q', 'What does a camera tracker actually look for in an image?', ['Features: small distinctive patches', 'Whole objects like tables and chairs', 'The brightest pixel', 'Faces of people'], 'Tracker tidak mengenali objek. Ia mencari feature: sudut, titik, tepi huruf.'),
('q', 'Which detector is fast enough for phones?', ['ORB', 'SIFT', 'RANSAC', 'SLAM'], 'Detector yang disebut: SIFT, SURF, ORB. ORB cukup cepat untuk HP. RANSAC dan SLAM bukan detector.'),
('q', 'Why is a shiny surface worse than a plain one for tracking?', ['Reflections move when you move, giving lying features', 'It has too many features', 'It absorbs the IMU signal', 'It makes the frame budget smaller'], 'Shiny lebih buruk dari plain: pantulan ikut bergerak, jadi feature-nya palsu.'),
('m', 'Which surfaces are feature-rich? (select all)', ['Printed fabric', 'Wood grain', 'A white wall', 'A cluttered shelf'], [0, 1, 3], 'Kain bermotif, serat kayu, tulisan, kerikil, rak berantakan = kaya feature. Tembok putih = miskin.'),
('q', 'The headset arrives in a new room with no map. What builds the map while locating itself?', ['SLAM', 'RANSAC', 'Homography', 'Reprojection'], 'SLAM = simultaneous localization and mapping. Map tumbuh saat kamera bergerak.'),
('q', 'A person walks past during capture. Why is that a problem?', ['Moving things give features that lie', 'People absorb light', 'It closes the loop too early', 'It lowers the refresh rate'], 'Benda bergerak memberi feature palsu. Tracker harus mengabaikannya, kalau tidak map-nya rusak. Rule: Stillness.'),
('q', 'Why do IMUs drift in position within seconds?', ['Acceleration is added up twice, errors too', 'They only measure light', 'They run at 72 Hz', 'They need features'], 'Untuk posisi, percepatan diintegrasikan dua kali, dan error kecil ikut terjumlah.'),
('q', 'Why does a headset predict slightly ahead?', ['So the image is ready when the head gets there', 'To save battery', 'To close the loop', 'To find more features'], 'Fuse IMU + kamera, lalu prediksi sedikit ke depan supaya gambar siap tepat waktu.'),
('tf', 'A blank white wall at 30 cm makes a headset lose position, like covering its cameras.', True, 'Benar. Tembok polos tidak punya feature, jadi hasilnya sama dengan kamera ditutup.'),
('q', 'Structure from motion recovers…', ['Where every photo was taken, plus a sparse point cloud', 'A textured mesh directly', 'The splat colours', 'The frame budget'], 'SfM: features, matching, poses, sparse cloud. Langkah pertama photogrammetry dan splatting.'),
('q', 'A photo whose pose cannot be found is…', ['Thrown away, leaving a hole where only it looked', 'Kept and stretched', 'Used to close the loop', 'Converted to a splat'], 'Foto tanpa pose dibuang. Bagian yang hanya dilihat foto itu jadi hole.'),
('q', 'Photos taken by turning on the spot fit together like a…', ['Panorama (one homography), with no depth', 'Mesh with texture', 'Closed loop', 'Gaussian splat'], 'Satu viewpoint = homography, tidak ada parallax, tidak ada depth.'),
('q', 'Which Capture Plan slot fixes "turned, not moved"?', ['PATH', 'SUBJECT', 'CONDITIONS', 'CHECK'], 'PATH: walk around ___ at about ___ cm.'),
('q', 'Which slot fixes ghosts from a person walking past?', ['SUBJECT', 'PATH', 'CONDITIONS', 'CHECK'], 'Stillness diperbaiki di SUBJECT: apa yang masuk dan apa yang tidak boleh ada di foto.'),
('q', 'Which slot fixes blurred photos?', ['CONDITIONS', 'PATH', 'SUBJECT', 'CHECK'], 'Light dan Texture diperbaiki di CONDITIONS (cahaya, permukaan, cara memegang HP).'),
('q', 'The Loop rule is fixed in which slots?', ['PATH and CHECK', 'SUBJECT only', 'CONDITIONS only', 'SUBJECT and CONDITIONS'], 'Loop: PATH (kembali ke awal) dan CHECK (cek foto terakhir sama dengan yang pertama).'),
('q', 'What does the CHECK slot answer?', ['How the Capturer knows the set is complete', 'Where to start walking', 'What light to use', 'Which object to scan'], 'CHECK mencegah foto blur yang tidak ketahuan.'),
('q', 'Tracker\'s Eye verdict when one or two links are weak:', ['Bent', 'Held', 'Broke', 'Lost'], 'Held = tidak ada flag. Bent = 1–2 weak link atau foto ditandai. Broke = broken link, 3 weak, mostly turning, loop terbuka.'),
('q', 'Tracker\'s Eye verdict with three weak links:', ['Broke', 'Bent', 'Held', 'Fine'], 'Tiga weak link atau lebih = broke.'),
('tf', 'Tracker\'s Eye uploads your photos to a server to check them.', False, 'Salah. Semua jalan lokal di HP, tidak ada yang di-upload.'),
('q', 'A set that HOLDS in Tracker\'s Eye…', ['Can still fail in a real tool', 'Will certainly reconstruct', 'Needs no full capture', 'Has a closed loop by definition only'], 'Tool ini hanya mengecek langkah pertama. Held belum jaminan, tapi broke hampir pasti gagal.'),
('q', 'How many photos for the full capture before Week 10?', ['60 to 150', '10 to 20', '24 to 40', '500+'], '24–40 untuk dicek di Tracker\'s Eye di kelas. Full capture: 60–150 foto.'),
('q', 'Rendering draws the scene how many times per frame on a headset?', ['Twice, once per eye', 'Once', 'Four times', 'It depends on the IMU'], 'Dua kamera virtual sekitar 6 cm terpisah, satu per mata.'),
('q', 'Time per frame at 72 Hz?', ['13.9 ms', '11.1 ms', '8.3 ms', '16.7 ms'], '1000 ÷ 72 = 13,9 ms.'),
('q', 'Meta: interactive apps must reach at least…', ['72 FPS', '60 FPS', '90 FPS', '120 FPS'], 'Minimal 72 FPS.'),
('q', 'Recommended motion-to-photon latency for headsets?', ['Below 50 ms', 'Below 500 ms', 'Below 5 s', 'Exactly 13.9 ms'], 'Doerner: < 50 ms. Abrash: di atas sekitar 20 ms terasa tidak nyata.'),
('q', 'What can reprojection NOT hide?', ['A scene that is simply too heavy to draw', 'A small head turn', 'Part of the latency', 'Prediction error'], 'Reprojection menggeser gambar terakhir, tapi scene yang terlalu berat tetap stutter.'),
('m', 'What fills the frame budget? (select all)', ['Triangles or splats', 'Draw calls', 'Texture memory', 'Overdraw'], [0, 1, 2, 3], 'Keempatnya.'),
('q', 'Quest 3 busy-scene draw-call target?', ['200 to 300', '80 to 200', '20 to 50', '1000+'], 'Quest 2: 80–200. Quest 3: 200–300.'),
('q', '"Do not draw what cannot be seen" is called…', ['Culling', 'Level of detail', 'Overdraw', 'Retopology'], 'Culling. LOD = triangle lebih sedikit untuk benda jauh.'),
# W10
('q', 'A radiance field stores…', ['How much light leaves each place in each direction', 'A surface of triangles', 'Only camera poses', 'A signed distance'], 'Radiance field bukan surface.'),
('q', 'Why can a NeRF not run on a headset?', ['Slow to train and slow to draw', 'It has no colour', 'It needs eye tracking', 'It has too few triangles'], 'NeRF bagus (shine, soft edge) tapi lambat.'),
('q', 'How is a Gaussian splat drawn fast?', ['By sorting and blending the blobs', 'By ray marching a network', 'By decimation', 'By culling every blob'], 'GPU men-sort dan mem-blend blob, cukup cepat untuk real time.'),
('m', 'What does each splat blob have? (select all)', ['Position', 'Size and shape', 'Transparency', 'A triangle index'], [0, 1, 2], 'Plus colour yang berubah sesuai arah pandang. Tidak ada triangle.'),
('q', 'Photogrammetry is weak on…', ['Shiny, see-through, plain and thin', 'Matte, solid, textured', 'Wood and brick', 'Hard edges'], 'Gagal di tempat matching gagal.'),
('q', '"Colour stretched over a place nobody saw" is a…', ['Skin', 'Floater', 'Hole', 'Splat'], 'Gap = kamera tidak pernah melihat. Skin = colour ditebak (Jerald §21.6).'),
('q', 'A splat cannot do…', ['Collision, relighting, exact edges', 'Shine and fuzz', 'Soft edges', 'View-dependent colour'], 'Splat = appearance, tidak ada surface.'),
('q', 'Best combination for something that must shine AND be picked up?', ['A splat to look at plus a rough mesh to collide with', 'A NeRF only', 'A splat only', 'A mesh with 4096 texture only'], 'Neither is better. Keduanya bisa digabung.'),
('m', 'Which are the four looks into a scan? (select all)', ['Along your path', 'Off your path', 'Behind or under', 'Very close'], [0, 1, 2, 3], 'Keempatnya. Di luar viewing region tool menebak.'),
('q', 'Your scan has a defect. What does Week 10 say to change?', ['The slot, not the tool', 'The tool, not the slot', 'The headset', 'Nothing'], 'Setiap defect punya penyebab di Capture Plan.'),
('q', 'Why measure one real length of your object?', ['A photo scan has no real size', 'To count triangles', 'To pick a licence', 'To close the loop'], 'Supaya di W11 ukurannya benar di app.'),
# W11
('q', 'Which is NOT a reason to generate instead of scan?', ['The object is matte and easy to photograph', 'It does not exist yet', 'It is too big or dangerous to walk around', 'It belongs to somebody else'], 'Benda matte yang mudah difoto lebih baik di-scan.'),
('q', 'Early research that asked an image model again and again whether each view looked right:', ['DreamFusion (2022)', 'Hunyuan3D 2.0 (2025)', 'NeRF (2020)', 'nvBench (2021)'], 'DreamFusion 2022. Hunyuan3D 2.0 (Tencent 2025) dua tahap: shape lalu texture.'),
('q', 'Many current generators work in two stages:', ['Shape first, then texture', 'Texture first, then shape', 'Splat first, then mesh', 'Decimate first, then retopology'], 'Contoh Hunyuan3D 2.0.'),
('m', 'Typical problems of a raw generated mesh (select all)', ['Too dense', 'Lighting painted into the texture', 'No real size', 'Exact real-world scale'], [0, 1, 2], 'Plus part yang menyatu dan teks kecil jadi noise.'),
('q', 'A real person\'s face in a generated asset needs…', ['Their written consent, even if photos are online', 'Nothing if the photo is public', 'Only a CC BY credit', 'A higher resolution'], 'Consent tertulis.'),
('q', 'Team X: valve 620,000 triangles, share 130,000. Ratio?', ['About 0.21', '4.8', '0.5', '0.13'], '130.000 ÷ 620.000 ≈ 0,21. Mereka pilih 0,2 → sekitar 124.000.'),
('q', '"A number you did not read after reducing…"', ['…is not evidence', '…is a share', '…is a ratio', '…is fine'], 'Count again setelah reduce.'),
('q', 'After decimation or retopology, check the silhouette from…', ['All four looks', 'The front only', 'The texture', 'The PLY header'], 'Outline yang pertama dilihat mata.'),
('q', 'For a splat over budget, what comes first?', ['Crop, then reduce the splat count', 'Retopology', 'Doubling the texture', 'Raising the refresh rate'], 'Crop dulu, lalu kurangi splat count sesuai share.'),
('q', 'Why can a generated model with many parts be costly?', ['Each part with its own material can be a draw call', 'Parts add real size', 'Parts reduce overdraw', 'Parts break CC BY'], 'Banyak part = banyak draw call.'),
('q', '"We reduced ___ from ___ to ___ by ___. We lost ___." This sentence is…', ['Part of the work, not an apology', 'Optional', 'Only for splats', 'Written before capture'], 'Setiap reduction ada yang hilang: ulir pipa, kilap chrome, label.'),
('m', 'Group Assignment 3 requires (select all)', ['One asset from your own phone capture', 'One generated asset', 'A provenance row for each', 'A NeRF running on the headset'], [0, 1, 2], 'Plus count sebelum/sesudah, frame rate terukur, screenshot dari headset. Tidak ada NeRF.'),
]

N[5] = [
# W12
('q', 'A render budget is time per frame at a refresh rate for…', ['One named chipset', 'Every device', 'The laptop', 'The average view'], 'Budget = frame time, refresh rate, satu chipset.'),
('q', 'Time per frame at 120 Hz?', ['8.3 ms', '11.1 ms', '13.9 ms', '12.0 ms'], '1000 ÷ 120 = 8,3 ms.'),
('tf', 'As the refresh rate rises, the frame time falls.', True, 'Benar. 72→90→120 Hz = 13,9→11,1→8,3 ms.'),
('q', 'Which headsets share the XR2 Gen 2 chipset class?', ['Quest 3 and Pico 4 Ultra', 'Quest 2 and Pico 4', 'Quest 2 and Quest 3', 'Pico 4 and Pico 4 Ultra'], 'Newer class: Quest 3, Pico 4 Ultra. Low end: Quest 2, Pico 4.'),
('q', 'Why does Group Assignment 4 require a low-end headset?', ['It is the harder promise', 'It is cheaper', 'It has eye tracking', 'It runs at 120 Hz'], 'Scene bisa muat di Quest 3 tapi gagal di Quest 2.'),
('tf', 'The Pico rows in the budget table are Meta\'s published figures.', False, 'Salah. Itu working assumption (disamakan dengan Quest sekelas) sampai diukur.'),
('q', 'What does a laptop lack that a headset has?', ['A headset compositor', 'A GPU', 'A CPU', 'A screen'], 'Chip dan layar berbeda, dan tidak ada headset compositor.'),
('q', 'On a Pico, what do you do before measuring?', ['Lock the CPU and GPU level', 'Turn on eye tracking', 'Install the app after the tool', 'Raise the refresh rate'], 'Supaya run bisa dibandingkan.'),
('m', 'The four overlay numbers (select all)', ['Average FPS', 'App GPU time', 'CPU use', 'Stale frames'], [0, 1, 2, 3], 'Keempatnya.'),
('q', 'At 90 Hz, FPS is 80 and App GPU time 12.5 ms. Bottleneck?', ['GPU', 'CPU', 'Network', 'None'], '12,5 > 11,1 ms dan FPS < 90, jadi GPU bound.'),
('q', 'At 90 Hz, FPS is 80 and App GPU time 7 ms. Bottleneck?', ['CPU', 'GPU', 'Refresh rate', 'Texture'], '7 < 11,1 ms tapi FPS masih di bawah 90, jadi CPU bound.'),
('q', 'GPU bound: which fix fits?', ['Reduce pixels and make the asset lighter', 'Cut objects and draw calls', 'Raise the refresh rate', 'Add more parts'], 'CPU bound baru dengan kurangi objek dan draw call.'),
('q', 'How long is the course test path?', ['60 seconds, three 20 s holds', '10 seconds', '5 minutes', 'One frame'], 'Start view, worst view, asset close up. Masing-masing 20 s.'),
('q', 'The worst view is the view with…', ['The most triangles or splats in sight', 'The calmest background', 'The start position', 'The lowest FPS on the laptop'], 'Pemain menoleh ke bagian scene yang paling ramai.'),
('tf', 'An average FPS over a calm view can show the budget is met.', False, 'Salah. Hanya worst view yang dihitung.'),
('q', 'Fixed foveation keeps the sharp zone…', ['In the middle of each lens', 'Where you look', 'At the edges', 'Nowhere'], 'Eye-tracked mengikuti gaze, tapi lab tidak punya eye tracking.'),
('q', 'What shows the cost of stronger foveation first?', ['Text and high-contrast detail near the edge', 'The centre of the view', 'The audio', 'The CPU use'], 'Pinggir jadi kasar. Cek label asset-mu.'),
('q', 'In WebXR on Quest Browser, fixedFoveation ranges from…', ['0 to 1', '1 to 10', '72 to 120', '-3 to +3'], 'Properti layer fixedFoveation 0–1 (experimental).'),
('q', 'Why change one lever at a time?', ['To know what paid', 'To save battery', 'Because tools only allow one', 'To lower latency'], 'Ubah satu, jalankan path lagi, catat sebelum dan sesudah.'),
('q', 'In split rendering…', ['Work is shared between server and headset', 'The server draws the whole frame', 'Each eye uses a different chip', 'Nothing runs on the headset'], 'Cloud = server menggambar seluruh frame.'),
('m', 'Three questions for any cloud/split design (select all)', ['What is sent?', 'What comes back?', 'What does the user see when the network drops?', 'What is the triangle count?'], [0, 1, 2], 'Tiga pertanyaan itu.'),
('q', 'Split and cloud rendering save the headset\'s chip but spend…', ['Latency', 'Triangles', 'Texture memory', 'Draw calls'], 'Round trip butuh waktu.'),
('q', 'Team X Quest 2: 58 FPS, 15.6 ms. After raising foveation: 70 FPS, 14.3 ms. Verdict?', ['Still not met', 'Met', 'CPU bound', 'Fine because Quest 3 is met'], '14,3 > 13,9 ms dan 70 < 72.'),
('tf', 'A build that does not run can still be reported as a result.', True, 'Benar, kalau didiagnosis: error pertama, yang dicoba, apa yang terukur.'),
('q', 'AI and numbers in your report:', ['AI may explain a number, not supply one', 'AI may estimate missing numbers', 'AI numbers count if labelled', 'AI is banned entirely'], 'Angka yang tidak dari headset bukan data.'),
# W13
('q', 'Mono sound gives the listener…', ['Nothing to find', 'Left-right only', 'Front-back only', 'All cues'], 'Suara sama di kedua telinga.'),
('q', 'How large is the time difference between your ears?', ['Less than a millisecond', 'About 200 ms', 'About 13.9 ms', 'About a second'], 'Kurang dari 1 ms.'),
('q', 'Why is the far ear quieter for high frequencies?', ['The head blocks them', 'The outer ear amplifies them', 'The HRTF removes them', 'Echo cancels them'], 'Head shadow = level difference.'),
('q', 'Time and level differences mainly tell you…', ['Left from right', 'Front from back', 'Up from down', 'Near from far'], 'Depan dan belakang bisa memberi time dan level difference yang sama.'),
('q', 'An HRTF is…', ['A pair of filters for each direction', 'A head tracker', 'A pure tone', 'A room echo'], 'Head-related transfer function.'),
('q', 'Besides front-back swaps, a generic HRTF can make sounds seem…', ['Inside your head', 'Louder', 'Higher pitched', 'Faster'], 'Front-back confusion dan suara di dalam kepala.'),
('q', 'You turn away and the sound gets louder in the ear turning away from it. The source is…', ['Behind you', 'In front of you', 'Above you', 'Inside your head'], 'Itu cara menoleh memecahkan front-back confusion.'),
('q', 'A pure tone is hard to locate because…', ['It has one frequency, so few cues', 'It is too loud', 'It is world-locked', 'It has too much echo'], 'Broadband membawa semua cue.'),
('q', 'A menu click should be…', ['Head-locked', 'World-locked', 'Ambisonic', 'Muted'], 'UI dan notifikasi ikut kepala.'),
('m', 'Good uses of an ambisonic background (select all)', ['Rain', 'A crowd', 'A 360 video', 'One alarm the user must find'], [0, 1, 2], 'Bukan untuk satu benda yang harus dicari.'),
('tf', 'A world sound that is head-locked breaks presence.', True, 'Benar.'),
('q', 'In Unity, a sound is spatial with…', ['Spatial blend 3D plus a spatializer', 'Spatial blend 2D', 'Mono and no spatializer', 'A higher refresh rate'], 'Meta XR Audio SDK di Quest.'),
('q', 'Sound Map slot "what the user learns that they cannot get by looking":', ['JOB', 'SOURCE', 'ANCHOR', 'TRIGGER'], 'SOURCE apa yang berbunyi, ANCHOR world/head, TRIGGER yang memicu, JOB fungsinya.'),
('q', 'The fifth sound that tells the user nothing new should be…', ['Cut', 'Made louder', 'Made ambisonic', 'Head-locked'], 'Potong suara yang tidak memberi info.'),
('q', 'In the voice loop, where does at least the "think" step run on a standalone headset?', ['In the cloud', 'On the headset GPU', 'In the IMU', 'In the browser cache'], 'Language model di cloud.'),
('q', 'What should the character do inside the gap?', ['Show at once that it heard: nod, short sound, light', 'Stay silent', 'Repeat the question', 'Lower the volume'], 'Isi gap-nya, karena tidak bisa dihilangkan.'),
('q', 'Speech recognition answers…', ['The transcript, not what the user meant', 'What the user meant', 'Only questions', 'Only in English'], 'Machine only has what it received.'),
('m', 'Causes of mishearing (select all)', ['A project term it does not know', 'Two people talking at once', 'The wrong recogniser language', 'Captions turned on'], [0, 1, 2], 'Enam penyebab: istilah proyek, nama bahasa lain, kata tertelan, noise, dua orang, bahasa salah.'),
('q', 'Voice Spec slot that chooses push to talk, wake word or always listening:', ['LISTEN', 'WAIT', 'VOICE', 'MISHEARD'], 'Always listening = mic selalu nyala: apa yang keluar dari headset?'),
('q', 'Why captions on the character\'s voice?', ['Noisy rooms, hearing loss, accents', 'To save frame time', 'To fix front-back confusion', 'To replace the HRTF'], 'VOICE: dari mulut karakter, world-locked, dengan captions.'),
('q', 'A cheap action was misheard. The rule says…', ['Just try it', 'Always confirm', 'Pretend it understood', 'Shut down'], 'Aksi mahal dicek dulu, aksi murah boleh dicoba. Never pretend.'),
('q', 'When sincerely asked, the character must…', ['Say it is not human', 'Stay in role', 'Ignore the question', 'Switch language'], 'Boleh tetap dalam peran, tapi harus jujur kalau ditanya serius.'),
('q', 'Meta Voice SDK in Unity processes speech through…', ['Wit.ai in the cloud', 'The headset IMU', 'Web Speech API on Quest', 'A local HRTF'], 'Speech recognition, dictation, TTS lewat Wit.ai.'),
('tf', 'Quest Browser supports Web Speech API speech recognition.', False, 'Salah. Jalan di Chrome desktop, tidak di Quest Browser. Build headset butuh cloud speech service.'),
('q', 'Whatever voice stack you use, the user\'s voice…', ['Leaves the headset', 'Stays on the headset', 'Is never recorded', 'Is turned into a splat'], 'Sebutkan di provenance log dan catatan privasi.'),
]

N[14] = [
('m', 'The four drawers before you believe a claim (select all)', ['WHO', 'TASK', 'MEASURE', 'COMPARED WITH'], [0, 1, 2, 3], 'Siapa, tugas apa, instrumen apa, dibandingkan dengan apa.'),
('q', '"Residents rated it 4.3 out of 5" — the biggest problem?', ['It cannot be checked: rated on what, by whom, against what?', 'The number is too low', 'It must be false', 'Ratings are banned in XR'], 'None of these numbers is necessarily false. They just cannot be checked.'),
('q', '"30% faster with AR" — operators did AR second. What may explain part of it?', ['Practice from the first run', 'Cybersickness', 'A higher refresh rate', 'The SUS score'], 'Order effect: latihan dari kondisi pertama.'),
('q', '"No one got sick" — sickness was asked before the session only. The flaw?', ['Nobody was asked afterwards', 'Too many testers', 'SSQ is not for headsets', 'Seated testing is unsafe'], 'SSQ harus sesudah headset.'),
('q', 'Rothbaum et al. (2000) used which test after fear-of-flying treatment?', ['A real round-trip flight', 'Only a questionnaire', 'A SUS score', 'A VR flight only'], 'Task nyata sebagai tes.'),
('q', 'In the flying study, how many of 15 wait-list participants flew?', ['1', '7', '14', '0'], 'Hanya 1 dari 15.'),
('q', 'By the 6-month follow-up, what share of treated participants had flown?', ['93%', '50%', '30%', '100%'], '93%.'),
('q', 'What did the two flying treatments compare?', ['Virtual airplane vs real airport exposure (plus wait-list)', 'SUS vs IPQ', 'Quest 2 vs Quest 3', 'Pilot vs full study'], 'Keduanya mengalahkan wait-list dan tidak berbeda satu sama lain.'),
('q', 'Boeing AR wiring: reported improvement in first-time quality?', ['90%', '30%', '13%', '93%'], '90% quality, 30% waktu. Cara ukurnya tidak disebut.'),
('q', 'What should you do with the Boeing numbers?', ['Find the original before you build on it', 'Dismiss them', 'Treat them as proven', 'Average them'], 'Normal untuk laporan industri.'),
('q', 'Robot arm study: closest the robot came to a palm?', ['13 cm', '25 cm', '0 cm', '3.4 cm'], 'Rata-rata 25 cm, tidak pernah di bawah 13 cm. 13 participant.'),
('q', 'Why was video see-through fastest possibly unfair?', ['Users already knew it from the pilot study', 'It had the most participants', 'It was tested last', 'It used eye tracking'], 'Familiarity can win a race.'),
('q', 'The LLM-steered rover chapter…', ['Describes how it works but reports no user study', 'Reports 13 participants', 'Reports SUS 85', 'Compares three headsets'], 'Single-turn, cek balasan tiap 2 detik.'),
('q', 'Your question: "Can people use it?" Instrument?', ['SUS', 'IPQ', 'SSQ', 'VLAT'], 'Usability = SUS.'),
('q', 'Your claim: "People feel they are there." Instrument?', ['IPQ', 'SUS', 'SSQ', 'None'], 'Presence = IPQ, hanya kalau presence bagian dari klaim.'),
('q', 'Which instrument belongs in every headset study?', ['SSQ', 'IPQ', 'SUS', 'NASA-TLX'], 'Cybersickness selalu dicek.'),
('q', '"A questionnaire tells you how it felt. Watching tells you…"', ['…where it broke', '…the SUS score', '…the frame rate', '…nothing'], 'Catat completion, waktu, tempat macet, ucapan user.'),
('q', 'How many statements in SUS?', ['10', '14', '16', '5'], 'SUS 10, IPQ 14, SSQ 16.'),
('q', 'SUS: how is an even item scored?', ['5 minus the answer', 'Answer minus 1', 'Answer times 2.5', 'Answer as is'], 'Ganjil: jawaban − 1. Genap: 5 − jawaban. Total × 2,5.'),
('q', 'Someone answers 3 on all ten SUS items. Score?', ['50', '30', '75', '60'], '(5×2 + 5×2) × 2,5 = 50.'),
('tf', 'A SUS of 70 means 70% of users were satisfied.', False, 'Salah. SUS 0–100 bukan persen.'),
('q', 'IPQ items are answered on…', ['A 7-point scale from −3 to +3', '1 to 5', '0 to 3', '0 to 100'], '14 item, 7 poin.'),
('q', 'Which IPQ items are reversed?', ['SP2, INV3, REAL1', 'SP1, INV1, REAL4', 'All even items', 'None'], 'Dibalik dulu, lalu mean per bagian.'),
('m', 'The four IPQ parts (select all)', ['General presence', 'Spatial presence', 'Involvement', 'Experienced realism'], [0, 1, 2, 3], '1 + 5 + 4 + 4 = 14 item, dilaporkan per bagian.'),
('q', 'What do you ask BEFORE the headset?', ['"Are you in your usual state of health?"', 'The full SSQ', 'The SUS', 'The IPQ'], 'SSQ sebelum sesi bisa priming orang melaporkan sakit lebih banyak.'),
('q', 'SSQ symptoms are rated…', ['0 to 3 (none to severe)', '1 to 5', '−3 to +3', '0 to 100'], '16 gejala.'),
('q', 'SSQ total severity =', ['(N + O + D) × 3.74', '(N + O + D) × 2.5', 'N × 9.54', 'Mean of all items'], 'Bobot subscale N 9,54, O 7,58, D 13,92.'),
('q', 'Within subjects designs suffer from…', ['Carry-over: learning, fatigue, sickness', 'Needing more people', 'No comparison at all', 'Reversed items'], 'Perbaiki dengan counterbalance.'),
('q', 'Counterbalancing means…', ['Half do A first, half do B first', 'Everyone does A only', 'Testing twice as many people', 'Reversing SUS items'], 'Mengatasi order effect.'),
('q', 'Between subjects: the trade-off?', ['No carry-over, but you need more people', 'Fewer people, more carry-over', 'No need for a pilot', 'Only works with SUS'], 'Tiap orang satu versi.'),
('q', 'You have only one app. What do you compare with?', ['A target written before testing, or your earlier build', 'A target set after seeing the score', 'Nothing', 'Another team\'s app score'], 'Tulis di slot CHANGE sebelum tes.'),
('q', 'The biggest flaw a pilot usually finds is in…', ['The task', 'The headset', 'The SUS formula', 'The consent line'], 'Tester melakukan persis yang tertulis di kartu.'),
('q', 'Task card "Tap the green button" is…', ['Too helpful: you measure reading', 'Too vague', 'Perfect', 'A consent line'], '"Explore the app" terlalu samar.'),
('q', 'A good task card is…', ['A goal plus a done condition', 'A list of button names', '"Explore the app"', 'A SUS item'], 'Tanpa nama tombol, menu path, warna.'),
('m', 'What may the moderator say? (select all)', ['"Please continue with the card."', '"What are you thinking now?"', '"Would you like to stop?"', '"Try the green button."'], [0, 1, 2], 'Selain itu diam.'),
('q', 'Ratings on a 1–5 scale should be reported as…', ['Median and range', 'Mean with two decimals', 'A percentage', 'A total only'], 'Data ordinal (Jerald Table 33.1).'),
('q', 'With five testers, can you write "users preferred our app"?', ['No: write what happened and what it suggests', 'Yes, if the SUS is high', 'Yes, if all five agree', 'Only with IPQ'], 'Kesimpulan milik orang yang diuji.'),
('q', '"The most useful line in your report" is…', ['What failed', 'The SUS average', 'The title', 'The consent line'], 'A study where everything worked was not looking.'),
('tf', 'Translating an instrument into Bahasa Indonesia is not allowed.', False, 'Salah. Boleh, tapi tulis sebagai limitation.'),
('q', 'The CHANGE slot of the Study Spec is written…', ['Before anyone tests', 'After the results', 'Only if SUS < 68', 'By the testers'], 'Supaya angkanya tidak membujukmu.'),
]

def build(k, z):
    qs = []
    for q in (z['questions'] if z else []):
        n = q['num']
        why, wrong = A[(k, n)]
        t = {'True or False': 'truefalse', 'Multiple-select Quiz': 'multi'}.get(q['type'], 'quiz')
        opts = q['options']
        item = {'id': f'k{k}-asli-{n:02d}', 'type': t, 'question': q['question'], 'options': opts,
                'answer': [opts.index(c) for c in q['correct']], 'explanation': plain(why), 'origin': 'kahoot',
                'classPct': float(q['pct_correct'][:-1])}
        if wrong: item['wrongWhy'] = plain(wrong)
        qs.append(item)
    rnd = random.Random(k)
    for i, x in enumerate(N[k], 1):
        item = {'id': f'k{k}-lat-{i:02d}', 'question': x[1], 'origin': 'latihan'}
        if x[0] == 'q':
            opts = x[2][:]; right = opts[0]; rnd.shuffle(opts)
            item.update(type='quiz', options=opts, answer=[opts.index(right)], explanation=x[3])
        elif x[0] == 'tf':
            item.update(type='truefalse', options=['True', 'False'], answer=[0 if x[2] else 1], explanation=x[3])
        else:
            item.update(type='multi', options=x[2], answer=x[3], explanation=x[4])
        qs.append(item)
    return {'id': f'kuis{k}' if k < 14 else 'w14', 'title': TITLE[k], 'timeLimit': 30, 'questions': qs}

d = json.load(open(os.path.join(ROOT, 'kuis/data/ringkasan-kuis.json')))
files = []
for k, z in [(4, d[0]), (5, d[1]), (14, None)]:
    f = f'kuis{k}.json' if k < 14 else 'w14.json'
    json.dump(build(k, z), open(os.path.join(H, 'soal', f), 'w'), ensure_ascii=False, indent=1)
    files.append(f)
json.dump(files, open(os.path.join(H, 'soal/daftar.json'), 'w'))
print('ok')
