Ein Reverse Proxy ist ein Server, der Anfragen aus dem Internet entgegennimmt und an einen oder mehrere Server dahinter weiterleitet. Der Browser spricht nur mit dem Reverse Proxy. Die Server dahinter sieht er nicht.

Betreiber setzen ihn vor allem für diese Aufgaben ein:
- **Lastverteilung:** Er verteilt die Anfragen auf mehrere Server.
- **Verschlüsselung:** Er verwaltet das Zertifikat und wickelt HTTPS an einer Stelle ab.
- **Zwischenspeicher:** Er beantwortet wiederholte Anfragen selbst und entlastet so die Server dahinter.
- **Schutz:** Er verbirgt die Adressen der Server dahinter und kann unerwünschte Anfragen abweisen.

Beispiel: Ein Reverse Proxy leitet Anfragen an `example.com/shop` an den Shop-Server und Anfragen an `example.com/blog` an den Blog-Server. Für den Besucher ist es eine einzige Website.

Ein normaler Proxy (Forward Proxy) steht dagegen auf der Seite der Nutzer. Er leitet ihre Anfragen ins Internet weiter, zum Beispiel aus einem Firmennetz.

Bekannte Programme für einen Reverse Proxy sind nginx, HAProxy und Traefik.

Basis: Trainingswissen, in diesem Gespräch nicht nachgeprüft. Confidence: medium.
