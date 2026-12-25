# Boru Kesitli Bakır İletkenler ile Kablosuz Enerji Aktarımı (WPT)

Yüksek frekanslı manyetik rezonans kuplajlı kablosuz enerji aktarımı (Wireless Power Transfer) sistemlerinde deri etkisini (skin effect) azaltmak amacıyla içi boş boru kesitli bakır iletkenler kullanılarak tasarlanan verici/alıcı bobinlerin analizi ve ölçüm sonuçları.

## Neden Boru Kesitli Bakır İletken?
100 kHz – 500 kHz aralığındaki anahtarlama frekanslarında akım iletkenin merkezinden ziyade dış yüzeyine yakın akar. Deri derinliği ($\delta$) şu ifade ile belirlenir:

$$\delta = \sqrt{\frac{\rho}{\pi f \mu_0 \mu_r}}$$

Örneğin 150 kHz frekansta bakır için deri derinliği yaklaşık **0.17 mm**'dir. Kalın etli boru kesitli bakır iletken kullanmak hem iletken ağırlığını düşürür hem de yüksek frekans AC direncini ($R_{AC}$) optimize ederek kalite faktörünü ($Q$) artırır.

## Proje İçeriği
- `calc/coil_resonance_calc.py`: Tek katmanlı düzlemsel/silindirik bobin endüktansı, deri derinliği, rezonans kondansatörü ($C = \frac{1}{(2\pi f_r)^2 L}$) ve kalite faktörü hesaplayıcı.
- `data/experiment_measurements.csv`: Farklı hava aralığı mesafelerinde ($d = 2\text{ cm} - 12\text{ cm}$) alınan verim ve çıkış gerilimi ölçümleri.

## Çalıştırma
```bash
python calc/coil_resonance_calc.py
```
