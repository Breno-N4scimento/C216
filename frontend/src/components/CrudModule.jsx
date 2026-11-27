
import { useCallback, useEffect, useState } from "react";
import { api } from "../services/api";

export function CrudModule({ title, endpoint, fields, columns }) {
    const [records, setRecords] = useState([]);
    const [formData, setFormData] = useState({});
    const [selectOptions, setSelectOptions] = useState({});
    const [editingId, setEditingId] = useState(null);
    const [isLoading, setIsLoading] = useState(true);
    const [error, setError] = useState("");

    const loadRecords = useCallback(async () => {
        setIsLoading(true);
        setError("");

        try {
            const data = await api.list(endpoint);
            setRecords(data);
        } catch (err) {
            setError(err.message || "Não foi possível carregar os registros.");
        } finally {
            setIsLoading(false);
        }
    }, [endpoint]);

    useEffect(() => {
        loadRecords();
    }, [loadRecords]);

    useEffect(() => {
        async function loadSelectOptions() {
            const selectFields = fields.filter(
                (field) => field.type === "select" && field.optionsEndpoint,
            );

            try {
                const results = await Promise.all(
                    selectFields.map(async (field) => ({
                        name: field.name,
                        options: await api.list(field.optionsEndpoint),
                    })),
                );

                const options = {};

                results.forEach((result) => {
                    options[result.name] = result.options;
                });

                setSelectOptions(options);
            } catch (err) {
                setError(err.message || "Não foi possível carregar as opções.");
            }
        }

        loadSelectOptions();
    }, [fields]);

    function handleChange(event) {
        const { name, value } = event.target;

        setFormData((current) => ({
            ...current,
            [name]: value,
        }));
    }

    function resetForm() {
        setFormData({});
        setEditingId(null);
    }

    async function handleSubmit(event) {
        event.preventDefault();
        setError("");

        try {
            const data = {};

            fields.forEach((field) => {
                const value = formData[field.name];

                if (value === undefined || value === "") {
                    return;
                }

                data[field.name] =
                    field.valueType === "number" || field.type === "number"
                        ? Number(value)
                        : typeof value === "string"
                            ? value.trim()
                            : value;
            });

            if (editingId !== null) {
                await api.update(endpoint, editingId, data);
            } else {
                await api.create(endpoint, data);
            }

            resetForm();
            await loadRecords();
        } catch (err) {
            setError(err.message || "Não foi possível salvar o registro.");
        }
    }

    function handleEdit(record) {
        const values = {};

        fields.forEach((field) => {
            values[field.name] = record[field.name] ?? "";
        });

        setFormData(values);
        setEditingId(record.id);
        setError("");
    }

    async function handleDelete(id) {
        const confirmed = window.confirm(
            "Tem certeza de que deseja excluir este registro?",
        );

        if (!confirmed) {
            return;
        }

        setError("");

        try {
            await api.remove(endpoint, id);
            setRecords((current) =>
                current.filter((record) => record.id !== id),
            );
        } catch (err) {
            setError(err.message || "Não foi possível excluir o registro.");
        }
    }

    return (
        <section className="space-y-6">
            <div className="grid gap-4 sm:grid-cols-2">
                <article className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
                    <p className="text-sm font-medium text-slate-500">
                        Total de {title.toLowerCase()}
                    </p>
                    <p className="mt-2 text-3xl font-bold text-slate-900">
                        {records.length}
                    </p>
                    <p className="mt-1 text-xs text-slate-400">
                        Registros cadastrados no sistema
                    </p>
                </article>

                <article className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
                    <p className="text-sm font-medium text-slate-500">
                        Situação do módulo
                    </p>
                    <div className="mt-3 flex items-center gap-2">
                        <span
                            className={`h-2.5 w-2.5 rounded-full ${isLoading
                                    ? "bg-amber-400"
                                    : error
                                        ? "bg-red-500"
                                        : "bg-emerald-500"
                                }`}
                        />
                        <p className="text-lg font-semibold text-slate-800">
                            {isLoading ? "Carregando" : error ? "Atenção necessária" : "Operacional"}
                        </p>
                    </div>
                    <p className="mt-1 text-xs text-slate-400">
                        Comunicação com o backend
                    </p>
                </article>
            </div>

            {error && (
                <div
                    role="alert"
                    className="flex items-start justify-between gap-4 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700"
                >
                    <p>{error}</p>
                    <button
                        type="button"
                        onClick={loadRecords}
                        className="shrink-0 font-semibold underline"
                    >
                        Tentar novamente
                    </button>
                </div>
            )}

            <form
                onSubmit={handleSubmit}
                className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm"
            >
                <div className="mb-6 flex items-center justify-between gap-3">
                    <div>
                        <h3 className="text-lg font-bold text-slate-900">
                            {editingId !== null ? "Editar registro" : "Novo cadastro"}
                        </h3>
                        <p className="mt-1 text-sm text-slate-500">
                            Preencha os campos abaixo.
                        </p>
                    </div>
                    <span className="rounded-lg bg-blue-50 px-3 py-1.5 text-xs font-semibold text-blue-700">
                        {editingId !== null ? "Edição" : "Cadastro"}
                    </span>
                </div>

                <div className="grid gap-5 sm:grid-cols-2">
                    {fields.map((field) => (
                        <label
                            key={field.name}
                            className="flex flex-col gap-2 text-sm font-medium text-slate-700"
                        >
                            {field.label}

                            {field.type === "select" ? (
                                <select
                                    name={field.name}
                                    value={formData[field.name] ?? ""}
                                    onChange={handleChange}
                                    required={field.required !== false}
                                    className="rounded-xl border border-slate-300 bg-white px-3 py-2.5 outline-none transition focus:border-blue-600 focus:ring-2 focus:ring-blue-100"
                                >
                                    <option value="">Selecione</option>

                                    {(selectOptions[field.name] || []).map((option) => (
                                        <option
                                            key={option[field.optionValue]}
                                            value={option[field.optionValue]}
                                        >
                                            {option[field.optionLabel]}
                                        </option>
                                    ))}
                                </select>
                            ) : (
                                <input
                                    type={field.type || "text"}
                                    name={field.name}
                                    value={formData[field.name] ?? ""}
                                    onChange={handleChange}
                                    required={field.required !== false}
                                    step={field.step}
                                    min={field.min}
                                    className="rounded-xl border border-slate-300 px-3 py-2.5 outline-none transition focus:border-blue-600 focus:ring-2 focus:ring-blue-100"
                                />
                            )}
                        </label>
                    ))}
                </div>

                <div className="mt-6 flex flex-wrap gap-3 border-t border-slate-100 pt-5">
                    <button
                        type="submit"
                        className="rounded-xl bg-blue-700 px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-blue-800"
                    >
                        {editingId !== null ? "Salvar alterações" : "Cadastrar"}
                    </button>

                    {editingId !== null && (
                        <button
                            type="button"
                            onClick={resetForm}
                            className="rounded-xl border border-slate-300 px-5 py-2.5 text-sm font-semibold text-slate-600 transition hover:bg-slate-50"
                        >
                            Cancelar
                        </button>
                    )}
                </div>
            </form>

            <div className="overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm">
                <div className="flex items-center justify-between border-b border-slate-100 px-6 py-5">
                    <div>
                        <h3 className="font-bold text-slate-900">Registros cadastrados</h3>
                        <p className="mt-1 text-sm text-slate-500">
                            Consulte e gerencie os dados.
                        </p>
                    </div>

                    <button
                        type="button"
                        onClick={loadRecords}
                        disabled={isLoading}
                        className="rounded-lg border border-slate-200 px-3 py-2 text-sm font-semibold text-slate-600 transition hover:bg-slate-50 disabled:opacity-50"
                    >
                        Atualizar
                    </button>
                </div>

                {isLoading ? (
                    <p role="status" className="p-8 text-center text-sm text-slate-500">
                        Carregando registros...
                    </p>
                ) : records.length === 0 ? (
                    <div className="p-10 text-center">
                        <p className="font-semibold text-slate-700">
                            Nenhum registro encontrado
                        </p>
                        <p className="mt-1 text-sm text-slate-500">
                            Utilize o formulário acima para realizar o primeiro cadastro.
                        </p>
                    </div>
                ) : (
                    <div className="overflow-x-auto">
                        <table className="w-full text-left text-sm">
                            <thead className="bg-slate-50 text-xs uppercase tracking-wide text-slate-500">
                                <tr>
                                    {columns.map((column) => (
                                        <th key={column.name} className="px-6 py-4 font-semibold">
                                            {column.label}
                                        </th>
                                    ))}
                                    <th className="px-6 py-4 font-semibold">Ações</th>
                                </tr>
                            </thead>

                            <tbody className="divide-y divide-slate-100">
                                {records.map((record) => (
                                    <tr
                                        key={record.id}
                                        className="transition hover:bg-slate-50"
                                    >
                                        {columns.map((column) => (
                                            <td
                                                key={column.name}
                                                className="whitespace-nowrap px-6 py-4 text-slate-600"
                                            >
                                                {column.lookup
                                                    ? selectOptions[column.lookup.optionsKey]?.find(
                                                        (option) =>
                                                            option[column.lookup.value] === record[column.name],
                                                    )?.[column.lookup.label] ?? "Cliente não encontrado"
                                                    : column.format
                                                        ? column.format(record[column.name])
                                                        : record[column.name] ?? "-"}
                                            </td>
                                        ))}

                                        <td className="whitespace-nowrap px-6 py-4">
                                            <div className="flex gap-4">
                                                <button
                                                    type="button"
                                                    onClick={() => handleEdit(record)}
                                                    className="font-semibold text-blue-700 hover:text-blue-900"
                                                >
                                                    Editar
                                                </button>

                                                <button
                                                    type="button"
                                                    onClick={() => handleDelete(record.id)}
                                                    className="font-semibold text-red-600 hover:text-red-800"
                                                >
                                                    Excluir
                                                </button>
                                            </div>
                                        </td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                )}
            </div>
        </section>
    );
}
