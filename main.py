I='clear'
H='cls'
G='nt'
E=input
A=print
import os as D,time as F,subprocess as B,sys,webbrowser as J
def C(text):
	for B in text:A(B,end='',flush=True);F.sleep(.01)
	A()
def O():D.system(H if D.name==G else I);A('\x1b[1;92m');A('╔════════════════════════════════════════╗');A('║          FOLLOW X.shybb breeee         ║');A('╚════════════════════════════════════════╝\x1b[0m');A('\x1b[1;90mBy Shohib | GitHub Automation\x1b[0m\n')
def L(repo_url,message):G='remote';F='main';E='add';D='origin';A='git';B.run([A,'init']);B.run([A,E,'.']);B.run([A,'commit','-m',message]);B.run([A,'branch','-M',F]);B.run([A,G,'remove',D],stderr=B.DEVNULL);B.run([A,G,E,D,repo_url]);B.run([A,'push','-u',D,F]);C('\nPush berhasil! Semua perubahan sudah dikirim.')
def M():
	N='Masukkan pesan commit: ';O();A('\x1b[1;97m[1]\x1b[0m Push Original Code (murni code sendiri)');A('\x1b[1;97m[2]\x1b[0m Push Non-Original Code (hasil modifikasi/ambil dari orang lain)');A('\x1b[1;97m[3]\x1b[0m Keluar\n');B=E('\x1b[1;96mPilih menu:\x1b[0m ')
	if B=='1':D.system(H if D.name==G else I);C('\n=== PUSH ORIGINAL CODE ===');J=E('\nMasukkan link repository GitHub kamu: ');K=E(N);C('\nSedang memproses push ke repository asli...');L(J,K)
	elif B=='2':D.system(H if D.name==G else I);C('\n=== PUSH NON-ORIGINAL CODE ===');J=E('\nMasukkan link repository GitHub baru: ');K=E(N);C('\nSedang menyiapkan push ke repository baru...');L(J,K)
	elif B=='3':C('\nTerima kasih sudah menggunakan tool ini.');sys.exit()
	else:C('\nPilihan tidak valid.');F.sleep(1);M()
if __name__=='__main__':J.open('https://www.instagram.com/x.shybb?igsh=eWM0cGUwc2hycWR6');C('Membuka Instagram X.shybb...');F.sleep(2);M()