
import { useState } from "react";
import { CrudModule } from "./components/CrudModule";

const modules = {
  clientes: {
    title: "Clientes",
    description: "Gerencie os dados e contatos dos clientes da oficina.",
    endpoint: "/clientes/",
    fields: [
      { name: "nome", label: "Nome" },
      { name: "telefone", label: "Telefone", type: "tel" },
      { name: "email", label: "E-mail", type: "email" },
      { name: "cpf", label: "CPF" },
    ],
    columns: [
      { name: "nome", label: "Nome" },
      { name: "telefone", label: "Telefone" },
      { name: "email", label: "E-mail" },
      { name: "cpf", label: "CPF" },
    ],
  },

  veiculos: {
    title: "Veículos",
    description: "Consulte e gerencie os veículos vinculados aos clientes.",
    endpoint: "/veiculos/",
    fields: [
      {
        name: "cliente_id",
        label: "Cliente",
        type: "select",
        valueType: "number",
        optionsEndpoint: "/clientes/",
        optionValue: "id",
        optionLabel: "nome",
      },
      { name: "marca", label: "Marca" },
      { name: "modelo", label: "Modelo" },
      { name: "ano", label: "Ano", type: "number", min: 1900 },
      { name: "placa", label: "Placa" },
    ],
    columns: [
      { name: "marca", label: "Marca" },
      { name: "modelo", label: "Modelo" },
      { name: "ano", label: "Ano" },
      { name: "placa", label: "Placa" },
      {
        name: "cliente_id",
        label: "Proprietário",
        lookup: {
          optionsKey: "cliente_id",
          value: "id",
          label: "nome",
        },
      },
    ],
  },

  pecas: {
    title: "Peças",
    description: "Controle o catálogo, os preços e as quantidades em estoque.",
    endpoint: "/pecas/",
    fields: [
      { name: "nome", label: "Nome" },
      { name: "descricao", label: "Descrição", required: false },
      { name: "codigo", label: "Código" },
      {
        name: "preco",
        label: "Preço (R$)",
        type: "number",
        min: 0,
        step: "0.01",
      },
      {
        name: "quantidade",
        label: "Quantidade",
        type: "number",
        min: 0,
        step: "1",
      },
    ],
    columns: [
      { name: "nome", label: "Nome" },
      { name: "codigo", label: "Código" },
      {
        name: "preco",
        label: "Preço",
        format: (value) =>
          Number(value).toLocaleString("pt-BR", {
            style: "currency",
            currency: "BRL",
          }),
      },
      { name: "quantidade", label: "Estoque" },
    ],
  },
};

const navigation = [
  { id: "clientes", label: "Clientes", symbol: "C" },
  { id: "veiculos", label: "Veículos", symbol: "V" },
  { id: "pecas", label: "Peças", symbol: "P" },
];

export default function App() {
  const [activeModule, setActiveModule] = useState("clientes");

  const currentModule = modules[activeModule];

  return (
    <div className="min-h-screen bg-slate-100 text-slate-800">
      <aside className="fixed inset-y-0 left-0 z-10 hidden w-64 flex-col border-r border-slate-200 bg-white md:flex">
        <div className="flex h-20 items-center gap-3 border-b border-slate-100 px-6">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-700 text-lg font-bold text-white">
            OF
          </div>
          <div>
            <h1 className="text-lg font-bold text-slate-900">
              Oficina Fácil
            </h1>
            <p className="text-xs text-slate-500">Sistema de gerenciamento</p>
          </div>
        </div>

        <nav aria-label="Menu principal" className="flex-1 px-4 py-7">
          <p className="mb-3 px-3 text-xs font-bold uppercase tracking-wider text-slate-400">
            Menu principal
          </p>

          <div className="space-y-1">
            {navigation.map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => setActiveModule(item.id)}
                aria-current={activeModule === item.id ? "page" : undefined}
                className={`flex w-full items-center gap-3 rounded-xl px-3 py-3 text-left text-sm font-semibold transition ${activeModule === item.id
                    ? "bg-blue-50 text-blue-800"
                    : "text-slate-600 hover:bg-slate-50 hover:text-slate-900"
                  }`}
              >
                <span
                  className={`flex h-8 w-8 items-center justify-center rounded-lg text-xs font-bold ${activeModule === item.id
                      ? "bg-blue-700 text-white"
                      : "bg-slate-100 text-slate-500"
                    }`}
                >
                  {item.symbol}
                </span>
                {item.label}
              </button>
            ))}
          </div>
        </nav>

        <div className="border-t border-slate-100 p-5">
          <p className="text-xs font-medium text-slate-500">
            C216 — Projeto acadêmico
          </p>
          <p className="mt-1 text-xs text-slate-400">Oficina Fácil v1.0</p>
        </div>
      </aside>

      <div className="md:pl-64">
        <header className="border-b border-slate-200 bg-white">
          <div className="mx-auto flex max-w-7xl items-center justify-between px-5 py-4 sm:px-8">
            <div className="md:hidden">
              <h1 className="text-lg font-bold text-slate-900">
                Oficina Fácil
              </h1>
            </div>
            <p className="hidden text-sm text-slate-500 md:block">
              Painel de gerenciamento
            </p>
            <span className="rounded-full bg-emerald-50 px-3 py-1 text-xs font-semibold text-emerald-700">
              Sistema acadêmico
            </span>
          </div>

          <nav
            aria-label="Menu principal mobile"
            className="flex gap-2 overflow-x-auto px-5 pb-3 md:hidden"
          >
            {navigation.map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => setActiveModule(item.id)}
                className={`whitespace-nowrap rounded-lg px-4 py-2 text-sm font-semibold ${activeModule === item.id
                    ? "bg-blue-700 text-white"
                    : "bg-slate-100 text-slate-600"
                  }`}
              >
                {item.label}
              </button>
            ))}
          </nav>
        </header>

        <main className="mx-auto max-w-7xl space-y-7 px-5 py-8 sm:px-8">
          <div>
            <p className="text-sm font-semibold text-blue-700">
              GERENCIAMENTO / {currentModule.title.toUpperCase()}
            </p>
            <h2 className="mt-2 text-3xl font-bold tracking-tight text-slate-900">
              {currentModule.title}
            </h2>
            <p className="mt-2 text-sm text-slate-500">
              {currentModule.description}
            </p>
          </div>

          <CrudModule
            key={activeModule}
            {...currentModule}
          />
        </main>
      </div>
    </div>
  );
}
