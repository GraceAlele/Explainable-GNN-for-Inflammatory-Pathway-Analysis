from captum.attr import IntegratedGradients

def explain(model, data):
    model.eval()
    ig = IntegratedGradients(model)

    attributions = ig.attribute(
        inputs=data.x,
        additional_forward_args=(data.edge_index, data.batch),
        target=0
    )

    return attributions
