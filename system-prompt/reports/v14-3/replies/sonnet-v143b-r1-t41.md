Ein Reverse Proxy ist ein Server, der vor einem oder mehreren anderen Servern steht und Anfragen für sie annimmt. Er leitet jede Anfrage an einen passenden Server weiter und schickt dessen Antwort an den Client zurück, zum Beispiel an einen Browser. Der Client spricht also nur mit dem Reverse Proxy.

Typische Aufgaben sind:

- **Lastverteilung:** Er verteilt die Anfragen auf mehrere Server.
- **TLS-Terminierung:** Er übernimmt die HTTPS-Verschlüsselung (TLS: Transport Layer Security) für die Server dahinter.
- **Caching:** Er speichert Antworten zwischen und liefert sie beim nächsten Mal selbst aus.
- **Schutz:** Er verbirgt die internen Server vor dem direkten Zugriff aus dem Internet, wenn das Netz entsprechend eingerichtet ist.

Der Unterschied zum normalen Proxy (Forward Proxy) liegt darin, wen er vertritt. Ein Forward Proxy arbeitet für die Clients, ein Reverse Proxy für die Server. Bekannte Programme dafür sind nginx, HAProxy und Traefik.

Basis: Trainingswissen über allgemein dokumentierte Begriffe, nicht nachgeprüft. Konfidenz: mittel.
