#coding:latin1
from numpy import*
r=arange
from scipy.ndimage import median_filter as M
if X[::27].mean()>5:X=M(X,3)
a,b=gradient(X)
z=(hypot(a,b)+30)**.7
a/=z
b/=z
u=maximum(0,1-abs((r(28)-4.95)/5.7-r(4)[:,None])*.8)
x=array([u@maximum(0,a*cos(t)+b*sin(t))**3@u.T for t in r(7)*pi/3.5])**.33
x-=x.mean(0)*.7
w=outer(frombuffer('Iõèfë_Û¸zkãy]fúéÒ^æ÷„PàúwWQç³ôè¥X]4è‰8B@¾X—±¦å/ROrkÞ[Çsó_C¿?áY±a*»4I(¡ŒC­ÒB/ç¿¥Þòªï¥X¸,µ§ø¸‡¤`!sŽ5Ì›„eLãB‰Óº%é ²0¤Êíê0PàdC•ÊŒÃG{a‡çÈyÌÁµ›Õá6_OªágÝÜ¥=Q·¬UKX¡Ú__l]¼<ÞÉüR<ÿúErîN´“|L{gmÅæœ6ë‚¥“¤É>8ÇÁ‡îkÛŽ‡¾|Ý?¾4d‹y‹™²ûy$Êœ„DX¨ÊÈ[›ã÷EEjàcs‡Jˆ.•­%ø(§úV4§!ÅlHmVòÛ0¹gm›É#‡‚/pÆ±0Á€m²Ü„~õ‡)Ñ4©¾¯»‡­µb<W9¥…ÃYœÉ†hZ“ÖÂÌØm²/•gò”Æé¥€Nl´—Ä&¯ ÁâK‡§}â^Œ"›]üœsUÓ¿çðü–,éVÆÏÆ(ÇÇ­c..áßA›`EÆA‡à†y¬"ÊYŠá*Ó‡áñü,>âmØ7H†SNúƒ6à£ö|B˜à°LY†gn(q±pQd±‰,È‡¡¿K¥ÂÞ€D?æüŠ‰ýáLm –	#Vª	éFÒ¬œ9²Jg²lkÆE]¥_áÝÌ”_¥ÌkúáÇ—ÆÌåm/+/¦IÙ=ÜÅB8tÊGæe‡îìé"£&KüEz£+¸ØË±mÒEkañq–Ä e•˜åCgÓš²7Š€ZÛåÙ"9”^fã,ß=¦L#hm½s‚©_Ë&*¹ÂHk?<.*à1´_A	ƒìå©t‰ö#Ï»oÁÁ_—p&*ïtA(ÆYÄQôéüÿ§¸	Òúm–eï²âÑNÏ{±»¢Blœ†ã;<c)_È1Šœ!U9çE@‚CƒDœ¸Y†“oâBÂ‡Ü“â›-ßÈDv]«D4è“ú¡¥_1e ¥éñiB© EÂy„¤ï¯¡ßQ6YEÄ_’E¬l­³iËQó`{NA¤}"Vž–äÕ‡ïø_Ò~?~D¯ðnEz¿¿Ây8‹«ÝM¯„N{Øß¥aA0Kr”ª€Ý8†ß,ù¡K	…Þ¥ºÅß4†‡­"^¾—dåYûâ‰ÿèy½•=³á¦Q¥Bæý¥÷(ÌÌYÒó¥Þ©#Ç¨_ÓÁÅÁÅBël‡9ôH½Ým|=Ó'.encode('L1'),'B'),[3,29,79])
p=abs((sin(w)+1j*sin(w*1.73)).reshape(26,-1)[:,:112]@(x-x.mean()).flat).argmax()