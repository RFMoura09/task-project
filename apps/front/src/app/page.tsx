import Image from "next/image";

export default function Home() {
  return (
    <div className="w-screen h-screen flex justify-center items-center bg-blue-500">
      <div className="p-5 w-8/12 bg-blue-100 shadow-md text-blue-950">
        <h2 data-testid="card-title" className="text-2xl mb-5">Tarefas</h2>
        <table className="w-full">
          <thead className="text-left">
            <tr data-testid="card-table-header">
              <th>Id</th>
              <th>Título</th>
              <th>Feito</th>
            </tr>
          </thead>
          <tbody className="even:bg-blue-200">
            <tr>
              <td className="font-bold">#1</td>
              <td>Testando aplicação</td>
              <td>Sim</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  );
}
