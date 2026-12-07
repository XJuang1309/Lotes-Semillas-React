import { useEffect, useState } from 'react';

export default function App() {
  const [lotes, setLotes] = useState([]);
  const [nombre_cultivo, setNombre_cultivo] = useState('');
  const [area_m2, setArea_m2] = useState('');
  const [descripcion_lote, setDescripcion_lote] = useState('');
  const [cantidad_semillas, setCantidad_semillas] = useState('');
  const [estado, setEstado] = useState('Cargando lotes...');
  const [guardando, setGuardando] = useState(false);
  const cargando = estado === 'Cargando lotes...';

  useEffect(() => {
    fetch('/api/lotes')
      .then((r) => {
        if (!r.ok) throw new Error();
        return r.json();
      })
      .then((datos) => {
        setLotes(datos);
        setEstado('');
      })
      .catch(() => setEstado('No se pudo cargar la lista.'));
  }, []);
  async function agregar(evento) {
    evento.preventDefault();
    if (!nombre_cultivo.trim() || guardando || cargando) return;
    setGuardando(true);
    try {
      const r = await fetch('/api/lotes', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          nombre_cultivo: nombre_cultivo.trim(),
          area_m2: Number(area_m2),
          descripcion_lote: descripcion_lote,
          cantidad_semillas: Number(cantidad_semillas),
        }),
      });
      if (!r.ok) throw new Error();
      const nuevo = await r.json();
      setLotes((actuales) => [...actuales, nuevo]);
      setNombre_cultivo('');
      setArea_m2('');
      setDescripcion_lote('');
      setCantidad_semillas('');
      setEstado('Lote agregado.');
    } catch {
      setEstado('No se pudo guardar el lote.');
    } finally {
      setGuardando(false);
    }
  }

  async function retirar(id) {
    try {
      const r = await fetch(`/api/lotes/${id}`, {
        method: 'DELETE',
      });
      if (!r.ok) throw new Error();
      setLotes((actuales) => actuales.filter((lote) => lote.id !== id));
      setEstado('Lote retirado.');
    } catch {
      setEstado('No se pudo retirar el lote.');
    }
  }

  return (
    <main>
      <h1>Registro de lotes de semillas</h1>

      <form onSubmit={agregar}>
        <p>
          <label htmlFor="nombre_cultivo">Nombre del cultivo</label>{' '}
          <input id="nombre_cultivo" value={nombre_cultivo} required maxLength={80} disabled={guardando} onChange={(e) => setNombre_cultivo(e.target.value)}/>
        </p>

        <p>
          <label htmlFor="area_m2">Área en m²</label>{' '}
          <input id="area_m2" type="number" min="1" disabled={guardando} value={area_m2} onChange={(e) => setArea_m2(e.target.value)}/>
        </p>

        <p>
          <label htmlFor="descripcion_lote">Descripción del lote</label>{' '}
          <input id="descripcion_lote" value={descripcion_lote} required maxLength={100} disabled={guardando} onChange={(e) => setDescripcion_lote(e.target.value)}/>
        </p>

        <p>
          <label htmlFor="cantidad_semillas">Cantidad de semillas</label>{' '}
          <input id="cantidad_semillas" type="number" min="1" disabled={guardando} value={cantidad_semillas} onChange={(e) => setCantidad_semillas(e.target.value)}/>
        </p>

        <button disabled={cargando || guardando || !nombre_cultivo.trim()}>
          Agregar lote
        </button>
      </form>

      <p role="status">{estado}</p>

      <ul>
        {lotes.map((lote) => (
          <li key={lote.id}> {lote.nombre_cultivo} — {lote.area_m2} m2 —{' '} {lote.descripcion_lote} — {lote.cantidad_semillas} semillas{' '}
            <button type="button" onClick={() => retirar(lote.id)}>
              Retirar
            </button>
          </li>
        ))}
      </ul>
    </main>
  );
}